-- Ardour の中（ardour8-lua）で動かす確認用のスクリプト（daw-check.mjs が呼ぶ）。
-- 開いたセッションの中身（トラック・区間・MIDI の音符・テンポ）を JSON に書き出す。
--   ARDOUR_PROBE_DIR＝セッションのフォルダ、ARDOUR_PROBE_NAME＝セッションの名前、ARDOUR_PROBE_OUT＝書き出す JSON
local dir, name, out = os.getenv("ARDOUR_PROBE_DIR"), os.getenv("ARDOUR_PROBE_NAME"), os.getenv("ARDOUR_PROBE_OUT")
local function q(s) s = tostring(s or ""); return '"' .. s:gsub('\\', '\\\\'):gsub('"', '\\"'):gsub('\n', '\\n') .. '"' end
local function num(v) if v == nil then return "null" end; return string.format("%.17g", v) end
local function bool(v) return v and "true" or "false" end

local s = load_session(dir, name)
if not s then
  local f = io.open(out, "w"); f:write('{"loaded":false}'); f:close()
  quit()
end
local tm = Temporal.TempoMap.read()
local parts = {}
parts[#parts + 1] = '{"loaded":true,"name":' .. q(s:name()) .. ',"sampleRate":' .. num(s:nominal_sample_rate()) .. ',"endSample":' .. num(s:current_end_sample())
-- テンポ: 1拍ごとに、その拍の少し後ろ（3分の1拍。テンポの変わり目にちょうど重ならない所）のテンポと時刻を読む
local tempos = {}
local endBeats = tm:quarters_at_sample(s:current_end_sample()):get_beats()
for b = 0, endBeats, 1 do
  local beats = Temporal.Beats(b, 640)
  tempos[#tempos + 1] = '{"beat":' .. num(b + 640 / 1920) .. ',"bpm":' .. num(tm:tempo_at_beats(beats):note_types_per_minute()) .. ',"sample":' .. num(tm:sample_at_beats(beats)) .. '}'
end
parts[#parts + 1] = ',"tempoAtBeats":[' .. table.concat(tempos, ",") .. ']'
local meter = tm:meter_at_beats(Temporal.Beats(0, 0))
parts[#parts + 1] = ',"meter":{"num":' .. num(meter:divisions_per_bar()) .. ',"den":' .. num(meter:note_value()) .. '}'

-- 一覧は、まわしている間じゅう変数で持っておく（持たないと、途中でごみ集めに消されて Ardour が落ちる。音符の多い曲で起きた）
local routes = {}
local routeList = s:get_routes()
for r in routeList:iter() do
  local t = r:to_track()
  local rs = '{"name":' .. q(r:name()) .. ',"muted":' .. bool(r:muted()) .. ',"isTrack":' .. bool(not t:isnil()) .. ',"audioIn":' .. r:n_inputs():n_audio() .. ',"audioOut":' .. r:n_outputs():n_audio() .. ',"midiIn":' .. r:n_inputs():n_midi()
  local regs = {}
  if not t:isnil() then
    local playlist = t:playlist()
    local regionList = playlist:region_list()
    for reg in regionList:iter() do
      local kind = reg:data_type():to_string()
      local x = '{"name":' .. q(reg:name()) .. ',"type":' .. q(kind) .. ',"position":' .. num(reg:position():samples()) .. ',"length":' .. num(reg:length():samples()) .. ',"start":' .. num(reg:start():samples())
      x = x .. ',"source":' .. q(reg:source(0):name()) .. ',"sourceLength":' .. num(reg:source(0):length():samples())
      local mr = reg:to_midiregion()
      if not mr:isnil() then
        local notes = {}
        local source = mr:midi_source(0)
        local model = source:model()
        local noteList = ARDOUR.LuaAPI.note_list(model)
        for note in noteList:iter() do
          local t0 = note:time()
          local t1 = t0 + note:length()
          notes[#notes + 1] = '[' .. num(t0:to_ticks()) .. ',' .. num(t1:to_ticks()) .. ',' .. num(tm:sample_at_beats(t0)) .. ',' .. num(tm:sample_at_beats(t1)) .. ',' .. note:note() .. ',' .. note:velocity() .. ',' .. note:channel() .. ']'
        end
        x = x .. ',"notes":[' .. table.concat(notes, ",") .. ']'
      else
        local ar = reg:to_audioregion()
        if not ar:isnil() then x = x .. ',"channels":' .. num(ar:n_channels()) end
      end
      regs[#regs + 1] = x .. '}'
    end
  end
  routes[#routes + 1] = rs .. ',"regions":[' .. table.concat(regs, ",") .. ']}'
end
parts[#parts + 1] = ',"routes":[' .. table.concat(routes, ",") .. ']}'
local f = assert(io.open(out, "w")); f:write(table.concat(parts)); f:close()
close_session()
quit()
