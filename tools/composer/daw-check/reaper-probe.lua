-- REAPER の中で動かす確認用のスクリプト（daw-check.mjs が呼ぶ）。
-- 開いたプロジェクトの中身（トラック・アイテム・MIDI の音符・テンポ）を JSON に書き出し、音にして（レンダー）、REAPER を閉じる。
--   REAPER_PROBE_OUT＝書き出す JSON、REAPER_PROBE_RENDER_DIR＝音にしたファイルの置き場（空ならレンダーしない）、
--   REAPER_PROBE_RESAVE＝REAPER 自身に保存し直させる先（空なら保存しない）、
--   REAPER_PROBE_SYNTH_DIR＝「MIDI の列に音源を入れると鳴るか」を確かめた音の置き場（空なら確かめない）
local out = os.getenv("REAPER_PROBE_OUT") or "/tmp/reaper-probe.json"
local renderDir = os.getenv("REAPER_PROBE_RENDER_DIR") or ""
local resave = os.getenv("REAPER_PROBE_RESAVE") or ""
local synthDir = os.getenv("REAPER_PROBE_SYNTH_DIR") or ""
local function q(s) s = tostring(s or ""); return '"' .. s:gsub('\\', '\\\\'):gsub('"', '\\"'):gsub('\n', '\\n') .. '"' end
local function num(v) if v == nil then return "null" end; return string.format("%.17g", v) end

local function collect()
  local parts = {}
  local bpm, bpi = reaper.GetProjectTimeSignature2(0)
  local _, projfn = reaper.EnumProjects(-1)
  local tsNum, tsDen = reaper.TimeMap_GetTimeSigAtTime(0, 0)
  parts[#parts + 1] = '{"app":' .. q(reaper.GetAppVersion()) .. ',"project":' .. q(projfn) .. ',"bpm":' .. num(bpm) .. ',"num":' .. num(tsNum) .. ',"den":' .. num(tsDen) .. ',"length":' .. num(reaper.GetProjectLength(0))
  local tm = {}
  for i = 0, reaper.CountTempoTimeSigMarkers(0) - 1 do
    local _, timepos, _, _, tbpm, tsn, tsd, linear = reaper.GetTempoTimeSigMarker(0, i)
    tm[#tm + 1] = '{"time":' .. num(timepos) .. ',"bpm":' .. num(tbpm) .. ',"num":' .. num(tsn) .. ',"den":' .. num(tsd) .. ',"linear":' .. (linear and "true" or "false") .. '}'
  end
  parts[#parts + 1] = ',"tempoMarkers":[' .. table.concat(tm, ",") .. ']'
  local tracks = {}
  for t = 0, reaper.CountTracks(0) - 1 do
    local tr = reaper.GetTrack(0, t)
    local _, name = reaper.GetTrackName(tr)
    local items = {}
    for i = 0, reaper.CountTrackMediaItems(tr) - 1 do
      local it = reaper.GetTrackMediaItem(tr, i)
      local take = reaper.GetActiveTake(it)
      local s = '{"position":' .. num(reaper.GetMediaItemInfo_Value(it, "D_POSITION")) .. ',"length":' .. num(reaper.GetMediaItemInfo_Value(it, "D_LENGTH"))
      if take then
        local src = reaper.GetMediaItemTake_Source(take)
        local slen, isqn = reaper.GetMediaSourceLength(src)
        s = s .. ',"type":' .. q(reaper.GetMediaSourceType(src, "")) .. ',"file":' .. q(reaper.GetMediaSourceFileName(src, "")) .. ',"sourceLength":' .. num(slen) .. ',"sourceLengthIsQN":' .. (isqn and "true" or "false")
        s = s .. ',"channels":' .. num(reaper.GetMediaSourceNumChannels(src)) .. ',"sampleRate":' .. num(reaper.GetMediaSourceSampleRate(src))
        if reaper.TakeIsMIDI(take) then
          local _, notes, ccs = reaper.MIDI_CountEvts(take)
          local list = {}
          for n = 0, notes - 1 do
            local _, _, _, sp, ep, ch, pitch, vel = reaper.MIDI_GetNote(take, n)
            list[#list + 1] = '[' .. num(sp) .. ',' .. num(ep) .. ',' .. num(reaper.MIDI_GetProjTimeFromPPQPos(take, sp)) .. ',' .. num(reaper.MIDI_GetProjTimeFromPPQPos(take, ep)) .. ',' .. pitch .. ',' .. vel .. ',' .. ch .. ']'
          end
          s = s .. ',"ccs":' .. num(ccs) .. ',"notes":[' .. table.concat(list, ",") .. ']'
        end
      end
      items[#items + 1] = s .. '}'
    end
    tracks[#tracks + 1] = '{"name":' .. q(name) .. ',"mute":' .. num(reaper.GetMediaTrackInfo_Value(tr, "B_MUTE")) .. ',"vol":' .. num(reaper.GetMediaTrackInfo_Value(tr, "D_VOL")) .. ',"pan":' .. num(reaper.GetMediaTrackInfo_Value(tr, "D_PAN")) .. ',"items":[' .. table.concat(items, ",") .. ']}'
  end
  parts[#parts + 1] = ',"tracks":[' .. table.concat(tracks, ",") .. ']'
  return parts
end

local function setRender(dir, pattern)
  reaper.GetSetProjectInfo_String(0, "RENDER_FILE", dir, true)
  reaper.GetSetProjectInfo_String(0, "RENDER_PATTERN", pattern, true)
  reaper.GetSetProjectInfo_String(0, "RENDER_FORMAT", "evaw", true) -- WAV（既定の設定）
  reaper.GetSetProjectInfo(0, "RENDER_SETTINGS", 0, true)           -- マスターのミックス
  reaper.GetSetProjectInfo(0, "RENDER_BOUNDSFLAG", 1, true)         -- プロジェクト全体
  reaper.GetSetProjectInfo(0, "RENDER_CHANNELS", 2, true)
  reaper.GetSetProjectInfo(0, "RENDER_SRATE", tonumber(os.getenv("REAPER_PROBE_RATE") or "44100"), true)
  reaper.GetSetProjectInfo(0, "RENDER_TAILFLAG", 0, true)
  reaper.GetSetProjectInfo(0, "RENDER_ADDTOPROJ", 0, true)
end

-- 「MIDI の列に音源を入れると鳴るか」: MIDI の列のうち最初の1本に、REAPER についてくる音源 ReaSynth を入れ、
-- その列だけを鳴らして音にする。プロジェクト（写し）を書きかえるので、ほかの確かめが全部すんでから行う。
local function synthTest()
  local target, targetName = nil, ""
  for t = 0, reaper.CountTracks(0) - 1 do
    local tr = reaper.GetTrack(0, t)
    local it = reaper.GetTrackMediaItem(tr, 0)
    local take = it and reaper.GetActiveTake(it)
    if not target and take and reaper.TakeIsMIDI(take) then
      target = tr
      local _, name = reaper.GetTrackName(tr)
      targetName = name
    end
    reaper.SetMediaTrackInfo_Value(tr, "B_MUTE", 1)
  end
  if not target then return '{"done":false,"why":"MIDI の列がない"}' end
  local fx = reaper.TrackFX_AddByName(target, "ReaSynth", false, -1)
  if fx < 0 then return '{"done":false,"why":"ReaSynth が見つからない"}' end
  reaper.SetMediaTrackInfo_Value(target, "B_MUTE", 0)
  setRender(synthDir, "reaper-synth")
  reaper.Main_OnCommand(42230, 0)
  return '{"done":true,"track":' .. q(targetName) .. ',"fx":"ReaSynth","file":' .. q(synthDir .. "/reaper-synth.wav") .. '}'
end

local function finish(parts, rendered)
  if resave ~= "" then reaper.Main_SaveProjectEx(0, resave, 0) end
  local synth = "null"
  if synthDir ~= "" then
    synth = synthTest()
    reaper.Main_OnCommand(40026, 0) -- ファイル: プロジェクトを保存（書きかえた写しを保存しておく。保存しないと、閉じるときに「保存しますか」の窓で止まる）
  end
  parts[#parts + 1] = ',"rendered":' .. q(rendered) .. ',"synth":' .. synth .. '}'
  local f = assert(io.open(out, "w")); f:write(table.concat(parts)); f:close()
  reaper.Main_OnCommand(40004, 0) -- ファイル: REAPER を終了
end

-- 読み込んだ直後は、テンポがまだ行きわたっていない（MIDI の時刻が 120 で数えられる）。少し待ってから読む。
local t0 = reaper.time_precise()
local function go()
  if reaper.time_precise() - t0 < 1.2 then reaper.defer(go) return end
  local parts = collect()
  local rendered = ""
  if renderDir ~= "" then
    setRender(renderDir, "reaper-render")
    reaper.Main_OnCommand(42230, 0) -- ファイル: いちばん新しい設定でレンダーし、終わったら窓を閉じる
    rendered = renderDir .. "/reaper-render.wav"
  end
  finish(parts, rendered)
end
go()
