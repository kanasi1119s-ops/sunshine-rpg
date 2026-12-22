-- Ardour の中（ardourN-lua）で動かす確認用のスクリプト（daw-check.mjs が呼ぶ）。
-- 「MIDI の列に音源を入れると鳴るか」: MIDI のトラックのうち最初の1本に、Ardour についてくる音源（Reasonable Synth）を入れ、
-- そのトラックだけを鳴らして、最初の音符の少し前から数秒再生し、マスターのメーターを読む。セッション（写し）は書きかえる。
--   ARDOUR_PROBE_DIR＝セッションのフォルダ、ARDOUR_PROBE_NAME＝セッションの名前、ARDOUR_PROBE_OUT＝書き出す JSON
local dir, name, out = os.getenv("ARDOUR_PROBE_DIR"), os.getenv("ARDOUR_PROBE_NAME"), os.getenv("ARDOUR_PROBE_OUT")
local function q(s) s = tostring(s or ""); return '"' .. s:gsub('\\', '\\\\'):gsub('"', '\\"'):gsub('\n', '\\n') .. '"' end
local function num(v)
  if v == nil or v ~= v then return "null" end
  if v == math.huge then return "200" end
  if v == -math.huge then return "-200" end -- メーターの「まったく音がない」は -inf。JSON に書けないので -200 にする
  return string.format("%.17g", v)
end
local function bool(v) return v and "true" or "false" end
local function write(text) local f = assert(io.open(out, "w")); f:write(text); f:close() end
local SYNTH = "https://community.ardour.org/node/7596" -- ACE Reasonable Synth（Ardour についてくる）

local s = load_session(dir, name)
if not s then write('{"done":false,"why":"セッションを開けない"}'); quit() end
local tm = Temporal.TempoMap.read()

-- 一覧は、まわしている間じゅう変数で持っておく（ardour-probe.lua と同じ理由）
local target = nil
local routeList = s:get_routes()
for r in routeList:iter() do
  local t = r:to_track()
  if not t:isnil() then
    if not t:to_midi_track():isnil() then
      if not target then target = r end
    end
    r:mute_control():set_value(1, PBD.GroupControlDisposition.NoGroup)
  end
end
if not target then write('{"done":false,"why":"MIDI のトラックがない"}'); close_session(); quit() end

-- 最初の音符の位置（サンプル）
local first = nil
local playlist = target:to_track():playlist()
local regionList = playlist:region_list()
for reg in regionList:iter() do
  local mr = reg:to_midiregion()
  if not mr:isnil() then
    local source = mr:midi_source(0)
    local model = source:model()
    local noteList = ARDOUR.LuaAPI.note_list(model)
    for note in noteList:iter() do
      local smp = tm:sample_at_beats(note:time())
      if first == nil or smp < first then first = smp end
    end
  end
end
if first == nil then write('{"done":false,"why":"音符がない"}'); close_session(); quit() end

local proc = ARDOUR.LuaAPI.new_plugin(s, SYNTH, ARDOUR.PluginType.LV2, "")
if proc:isnil() then write('{"done":false,"why":"音源（Reasonable Synth）が見つからない"}'); close_session(); quit() end
local added = target:add_processor_by_index(proc, 0, nil, true)
target:mute_control():set_value(0, PBD.GroupControlDisposition.NoGroup)
for _ = 1, 10 do ARDOUR.LuaAPI.usleep(100000) end -- 出力がマスターにつながるのを待つ

local audioOut = target:n_outputs():n_audio()
local connected = false
if audioOut > 0 then
  local port = target:output():nth(0)
  if not port:isnil() then connected = port:connected_to("Master/audio_in 1") end
end

local rate = s:nominal_sample_rate()
local from = math.max(0, first - math.floor(rate * 0.3))
local master = s:master_out()
s:request_locate(from, false, ARDOUR.LocateTransportDisposition.MustStop, ARDOUR.TransportRequestSource.TRS_UI)
for _ = 1, 6 do ARDOUR.LuaAPI.usleep(100000) end
local quiet = master:peak_meter():meter_level(0, ARDOUR.MeterType.MeterPeak) -- 再生する前（音がないはず）
s:request_roll(ARDOUR.TransportRequestSource.TRS_UI)
local peak = -200
local rolled = false
for _ = 1, 40 do
  ARDOUR.LuaAPI.usleep(100000)
  if s:transport_rolling() then rolled = true end
  local v = master:peak_meter():meter_level(0, ARDOUR.MeterType.MeterPeak)
  if v > peak then peak = v end
end
s:request_stop(false, false, ARDOUR.TransportRequestSource.TRS_UI)
for _ = 1, 3 do ARDOUR.LuaAPI.usleep(100000) end

write('{"done":true,"track":' .. q(target:name()) .. ',"plugin":' .. q(proc:display_name()) .. ',"added":' .. num(added) .. ',"audioOut":' .. num(audioOut) .. ',"connected":' .. bool(connected)
  .. ',"firstNoteSample":' .. num(first) .. ',"rolled":' .. bool(rolled) .. ',"quietDb":' .. num(quiet) .. ',"masterPeakDb":' .. num(peak) .. '}')
close_session()
quit()
