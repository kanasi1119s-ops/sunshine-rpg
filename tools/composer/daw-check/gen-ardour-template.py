# Ardour が作った空のセッション（音のトラック1本「Stem A」・MIDI のトラック1本「MIDI A」）から、
# 書き出し用のひな形（tools/composer/ardour-template.mjs）を作る。
#   python3 gen-ardour-template.py <ref1.ardour> <出力する ardour-template.mjs> [Ardour の版（例 8.4）]
# ふつうは make-ardour-template.sh から呼ぶ。
import json
import re
import sys

if len(sys.argv) < 3:
    sys.exit('使い方: python3 gen-ardour-template.py <ref1.ardour> <出力する ardour-template.mjs> [Ardour の版]')
ref_path, out_path = sys.argv[1], sys.argv[2]
ardour_version = sys.argv[3] if len(sys.argv) > 3 else '8.4'
src = open(ref_path, encoding='utf8').read().split('\n')
session_version = re.search(r'<Session version="(\d+)"', '\n'.join(src[:5])).group(1)


def js(s):
    return json.dumps(s, ensure_ascii=False)


def block(start_pat, end_tag):
    i = next(k for k, l in enumerate(src) if re.search(start_pat, l))
    j = next(k for k in range(i, len(src)) if src[k].strip() == end_tag)
    return src[i:j + 1]


def dedent(lines):
    n = min(len(l) - len(l.lstrip()) for l in lines if l.strip())
    return [l[n:] for l in lines]


def triggers(lines):
    """クリップ置き場（Trigger）16個を、{{TRIGGERS}} の1行に置きかえる。見本の1個を返す。"""
    out = []
    sample = None
    done = False
    for l in lines:
        if l.strip().startswith('<Trigger '):
            if sample is None:
                sample = re.sub(r'index="\d+"', 'index="{{INDEX}}"', l.strip())
            if not done:
                out.append(' ' * (len(l) - len(l.lstrip())) + '{{TRIGGERS}}')
                done = True
            continue
        out.append(l)
    return out, sample


def norm_port(lines, port_name, children):
    """ポート1つ（<Port name="…">）の中身を、決まった形に置きかえる。
    Ardour がトラックの出力をマスターにつなぐのは少しあとなので、保存したタイミングによって、つなぎ先が
    書かれていない・2回書かれている、ということがある。どのタイミングで保存したセッションからでも、同じひな形になるようにする。"""
    out = []
    i = 0
    found = False
    while i < len(lines):
        l = lines[i]
        m = re.match(r'(\s*)<Port name="' + re.escape(port_name) + r'" ([^>]*?)(/?)>\s*$', l)
        if not m:
            out.append(l)
            i += 1
            continue
        found = True
        ind, attrs, selfclose = m.group(1), m.group(2).rstrip(), m.group(3)
        if not selfclose:
            while lines[i].strip() != '</Port>':
                i += 1
        i += 1
        out.append(ind + '<Port name="' + port_name + '" ' + attrs + '>')
        out.extend(ind + '  ' + c for c in children)
        out.append(ind + '</Port>')
    assert found, 'ポートが見つかりません: ' + port_name
    return out


midi_ports = dedent(block(r'<MIDIPorts>', '</MIDIPorts>'))
config = dedent(block(r'<Config>', '</Config>'))
click = dedent(block(r'<Click>', '</Click>'))
speakers = dedent(block(r'<Speakers>', '</Speakers>'))
master = dedent(block(r'<Route [^>]*name="Master"', '</Route>'))
audio = dedent(block(r'<Route [^>]*name="Stem A"', '</Route>'))
midi = dedent(block(r'<Route [^>]*name="MIDI A"', '</Route>'))

# つなぎ先を、決まった形にそろえる（norm_port の説明）
for ch in (1, 2):
    master = norm_port(master, 'Master/audio_in %d' % ch, ['<Connection other="Stem A/audio_out %d"/>' % ch])
    master = norm_port(master, 'Master/audio_out %d' % ch, ['<ExtConnection for="JACK"/>', '<ExtConnection for="JACK" other="system:playback_%d"/>' % ch])
    audio = norm_port(audio, 'Stem A/audio_in %d' % ch, ['<ExtConnection for="JACK"/>', '<ExtConnection for="JACK" other="system:capture_%d"/>' % ch])
    audio = norm_port(audio, 'Stem A/audio_out %d' % ch, ['<Connection other="Master/audio_in %d"/>' % ch])
    click = norm_port(click, 'Click/audio_out %d' % ch, ['<ExtConnection for="JACK"/>', '<ExtConnection for="JACK" other="system:playback_%d"/>' % ch])

audio, trig_audio = triggers(audio)
midi, trig_midi = triggers(midi)


def prep_track(lines, name, playlist_attr):
    t = '\n'.join(lines)
    t = t.replace(name, '{{NAME}}')
    t = re.sub(playlist_attr + r'="\d+"', playlist_attr + '="{{PLAYLIST}}"', t)
    t = re.sub(r'(<PresentationInfo order=")\d+(")', r'\1{{ORDER}}\2', t)
    t = re.sub(r'(<MuteMaster [^>]*muted=")0(")', r'\1{{MUTED}}\2', t)
    t = re.sub(r'(<Controllable name="mute" id="\d+" flags="[^"]*" value=")0(")', r'\1{{MUTED}}\2', t)
    assert '{{MUTED}}' in t and t.count('{{MUTED}}') == 2, t.count('{{MUTED}}')
    assert '{{PLAYLIST}}' in t and '{{ORDER}}' in t
    return t


audio_t = prep_track(audio, 'Stem A', 'audio-playlist')
midi_t = prep_track(midi, 'MIDI A', 'midi-playlist')
master_t = '\n'.join(master)
# マスターの入力: つながっているトラックの出力（トラックの数だけ並べる）
master_t = master_t.replace('<Connection other="Stem A/audio_out 1"/>', '{{MASTER_IN_1}}').replace('<Connection other="Stem A/audio_out 2"/>', '{{MASTER_IN_2}}')
assert '{{MASTER_IN_1}}' in master_t and '{{MASTER_IN_2}}' in master_t
# マスターの音量（フェーダー）: 音を全部足したときに割れないように、書き出しのときに決める
master_t, n = re.subn(r'(<Controllable name="gaincontrol" id="\d+" flags="GainLike" value=")1(")', r'\1{{MASTER_GAIN}}\2', master_t)
assert n == 1, n

out = []
out.append('// Ardour のセッションのひな形（Ardour ' + ardour_version + ' が作った空のセッション＝音のトラック1本・MIDI のトラック1本から、機械で取り出したもの）。')
out.append('// 作り直すとき: tools/composer/daw-check/make-ardour-template.sh（ardour8-lua で空のセッションを作り、gen-ardour-template.py で取り出す）。')
out.append('// {{NAME}}＝トラック名、{{PLAYLIST}}＝プレイリストの id、{{ORDER}}＝並び順、{{MUTED}}＝消音（0/1）、{{MASTER_GAIN}}＝マスターの音量、{{TRIGGERS}}＝クリップ置き場16個、id="数字" は書き出しのときに新しい番号へ付けかえる。')
out.append('export const SESSION_VERSION = ' + js(session_version) + ';')
out.append('export const MIDI_PORTS_XML = ' + js('\n'.join(midi_ports)) + ';')
out.append('export const CONFIG_XML = ' + js('\n'.join(config)) + ';')
out.append('export const CLICK_XML = ' + js('\n'.join(click)) + ';')
out.append('export const SPEAKERS_XML = ' + js('\n'.join(speakers)) + ';')
out.append('export const MASTER_ROUTE_XML = ' + js(master_t) + ';')
out.append('export const AUDIO_ROUTE_XML = ' + js(audio_t) + ';')
out.append('export const MIDI_ROUTE_XML = ' + js(midi_t) + ';')
out.append('export const AUDIO_TRIGGER_XML = ' + js(trig_audio) + ';')
out.append('export const MIDI_TRIGGER_XML = ' + js(trig_midi) + ';')
open(out_path, 'w', encoding='utf8').write('\n'.join(out) + '\n')
print('ひな形を書いた:', out_path, '（音のトラック', audio_t.count('\n') + 1, '行・MIDI のトラック', midi_t.count('\n') + 1, '行・マスター', master_t.count('\n') + 1, '行）')
