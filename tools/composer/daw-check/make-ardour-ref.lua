-- Ardour に、空のセッション（音のトラック1本「Stem A」・MIDI のトラック1本「MIDI A」）を作らせる。
-- ひな形（../ardour-template.mjs）の元になる。使い方は make-ardour-template.sh。
local dir = os.getenv("ARDOUR_REF_DIR")
assert(dir and dir ~= "", "ARDOUR_REF_DIR に、作る場所を書いてください")
local s = create_session(dir, "ref1", 48000)
assert(s, "セッションを作れませんでした")
s:new_audio_track(2, 2, nil, 1, "Stem A", ARDOUR.PresentationInfo.max_order, ARDOUR.TrackMode.Normal, true)
s:new_midi_track(ARDOUR.ChanCount(ARDOUR.DataType("midi"), 1), ARDOUR.ChanCount(ARDOUR.DataType("audio"), 2), true, ARDOUR.PluginInfo(), nil, nil, 1, "MIDI A", ARDOUR.PresentationInfo.max_order, ARDOUR.TrackMode.Normal, true)
-- トラックの出力をマスターにつなぐ処理は、少しあとで行われる。つながってから保存する（待たないと、つながっていないセッションができる）
for _ = 1, 20 do ARDOUR.LuaAPI.usleep(100000) end
s:save_state("", false, false, false, false, false)
close_session()
quit()
