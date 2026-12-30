import proSounds from "./pro-sounds.json";
import { FX_TYPES, FX_INFO, type FxSpec } from "./fx-chain";
import { applyGuitarTone, GUITAR_TONES } from "./guitar-tones";
import { noteNameToMidi } from "./note";
import { buildNewSong, NEW_SONG_FEELS, type NewSongFeel } from "./newsong";
import { DRUM_GENRES, drumMixFor, swingForGenre } from "./drum-genres";
import { prepareSong } from "./song-plan";
import { expandSongExtras } from "./song-expand";
import { barChordsOf, checkLoop, isLoopSpec } from "./loop-check";
import { buildSongMeta } from "./song-meta";
import { getMotif } from "./motif";
import { applyNaturalDynamics } from "./dynamics";
import { applyMutesToNotes, applyPartSections, applySections, autoSections, checkArrangement, fitSections, muteRanges, parseLayers, parsePartSections, parseSections, resolveModulate, SECTION_KINDS, TRANSITIONS, transposeTrack, type ArrangeOptions, type CrashAt, type Modulate, type PartSectionSpec, type Section, type SectionKind, type Transition } from "./arrangement";
import { parseTripletGrid } from "./triplet-grid";
import { applyGroupingToDrums, beatsOk, BEATS_CHOICES, MAX_BEATS, MIN_BEATS, parseGrouping } from "./meter";
import { applyHihatSections, applyTrapRolls } from "./drum-extras";
import { applyGrooveFeel, resolveTempoMap, RHYTHM_GUIDE_ADDENDUM, scoreRhythmFields, trackRhythmFields, type RhythmPartFields, type RhythmSongFields } from "./rhythm-options";
import { applyScene, ENERGY_CURVES, parseEnergy, SCENE_NAMES, sceneSections } from "./scene";
import { AI_PART_EXTRA_SCHEMA, AI_SONG_EXTRA_SCHEMA, type AiPartExtras, type AiSongExtras } from "./ai-song-extras";
import { autoArticulation, accentTopNotes } from "./articulation";
import { applyBreath, BREATH_INSTRUMENTS, checkInstrumentUsage } from "./instrument-range";
import { chordBarsOf, expandParts, partTrackExtras, readSongScale, shiftEvents, type ExpandCtx } from "./part-expand";
import { applyGuitarEvents, deadNoteEvent, deadNoteName, expandNoteSugar } from "./guitar-tech";
import { checkScaleUsage } from "./scale-check";
import { sceneScaleWarning } from "./scene-scales";
import { AI_PART_JPOP_SCHEMA, AI_SONG_JPOP_GUIDE, AI_SONG_JPOP_SCHEMA, type AiPartJpop, type AiSongJpop } from "./jpop-clean";
import { applyJpopSong } from "./jpop-feel";
import { KEYS_AMP_TYPES, type KeysAmpType } from "./amp-keys";
import { REST, type AmpSetting, type Instrument, type NoteEvent, type Score, type Track } from "./score";

/**
 * AIが書く「曲の設計図」（AIソング形式）と、それを曲（Score）に組み立てる道具。
 * 作曲ソフトの「AIに作曲してもらう」（APIキーで Claude を呼ぶ）と、Claude Code から使う
 * `node tools/composer/song.mjs`（`.claude/skills/compose-song/`）の両方が、この形式を使う。
 */
/** 音色（patch）の名前 → GM番号。シンセ・パッド・FXと、ギターの音色（リードギターを歪まないクリーンにしたいとき）。声に似た音（85, 91）は入れない。 */
export const SYNTH_PATCHES: Record<string, number> = {
  nylonGuitar: 24, steelGuitar: 25, jazzGuitar: 26, cleanGuitar: 27, mutedGuitar: 28,
  acousticBass: 32, fretlessBass: 35, slapBass: 36, synthBass1: 38, synthBass2: 39, synthStrings1: 50, synthStrings2: 51,
  violin: 40, squareLead: 80, sawLead: 81, calliope: 82, chiff: 83, charang: 84, fifths: 86, bassLead: 87,
  newAge: 88, warmPad: 89, polysynth: 90, bowedGlass: 92, metalPad: 93, halo: 94, sweep: 95,
  // オーケストラの独奏・合奏（作曲ソフトの「オーケストラ音源」＝VSCO 2 CE の録音で鳴る。書き出しでは自動で選ばれる）
  viola: 41, cello: 42, contrabass: 43, pizzicato: 45, timpani: 47, stringEnsemble: 48, slowStrings: 49,
  trumpet: 56, trombone: 57, tuba: 58, horn: 60, brassSection: 61, oboe: 68, bassoon: 70, clarinet: 71, piccolo: 72, flute: 73,
  glockenspiel: 9, marimba: 12, churchOrgan: 19, reedOrgan: 20,
  // 鍵盤系の追加音源（作曲ソフトで鍵盤の音源を選ぶと鳴る。選ばないと標準の音）
  honkyTonk: 3, clavinet: 7, celesta: 8, vibraphone: 11, tenorSax: 66, kalimbaReal: 108, xylophone: 13, percussiveOrgan: 17, rockOrgan: 18, accordion: 21, synthBrass1: 62, synthBrass2: 63,
  rotoTom: 117, cannonTom: 118, inchTom: 119, kickTrigger: 120, impactHit: 121,
  // 2026-10-20 ジャンル別の追加音源（作曲ソフトで使う曲だけ録音・合成の音源が重なる）
  guitarNoise: 2, altoSax: 65, bariSax: 67, mutedTrumpet: 59, folkHarp: 111, tinWhistle: 78, frameDrum: 116, pluckSynth: 85, supersawPad: 122, glassPluck: 123, chipPulse25: 124, chipPulse12: 125, reeseBass: 34, fxRiser: 126,
  // 2026-10-22 ギターの飾り（EG-IPT の DI 録音。CC BY 4.0）。パートの amp に通して使う
  guitarFx: 15, guitarSlideUp: 22, guitarSlideDown: 64,
  // 2026-10-22 本物のシンバルの効果音（CrocellKit・オスロ大学の録音。CC BY 4.0）。逆再生・スウェルは音符の終わりに山が来る
  cymbalFx: 127,
  // 2026-10-22 ベースのミュート系の短い音（--bass bnb／bnb-loud のときだけ本物の録音: 強さ 1〜100＝ゴーストノート、101〜127＝スタッカート）
  bassMute: 37,
  // 2026-10-25 現代的なシンセ（自作の合成・ステレオ。ボカロ・J-POP・フューチャーベース向け。docs/sound/modern-synth-study.md）
  modernLead: 1, modernSupersaw: 5, fbChord: 10, modernPluck: 23, popBell: 31, modernBass: 44, vocalChop: 69, modernPad: 74, kawaiiArp: 76, brightLead: 112,
  seasonFx: 105, voiceLeadModern: 92, popKeys: 94, popLeadClear: 96, picoLead: 97, picoLeadRound: 98,
  // 2026-10-25 Surge XT（プロ用の無料シンセ・GPL3。鳴らした音は自由に使える）のプリセットを録ったリード。人間が聴いて選んだもの
  //   surgeTropics＝明るく抜ける（Raving In The Tropics）・surgeHappySaws＝あたたかいソーの重ね（Happy Saws）・
  //   surgeFormantPulse＝声のような丸いパルス（Formant Pulse）・surgeDnaSeq＝はずむポップ感（DNA Sequencer）
  surgeTropics: 54, surgeHappySaws: 91, surgeFormantPulse: 93, surgeDnaSeq: 113,
  //   surgeParaphonic＝フォンク向けの、こもって歪む帯域のリード（Paraphonic NL Bandpass Lead）・surgeResofest＝宇宙の曲向けの、共鳴がうねるリード（Resofest 1）
  surgeParaphonic: 95, surgeResofest: 114,
  // Surge XT のパッド（バンク 1。surgePadHineVertigo＝うねって流れる・surgePadNeverending＝終わらない広がり・surgePadSparkly＝きらきら・surgePadVerbPad＝響きの多い・surgePadCrystals＝結晶のような・surgePadNewtonWasEvil＝暗く重い・surgePadStringPad＝弦のような・surgePadMwPulsating＝脈打つ・surgePadBellPad＝ベルの混ざった・surgePadBright＝明るい・surgePadFifths6＝5度の重なり・surgePadClassicStrings＝昔ながらのシンセの弦・surgePadBowed＝弓でこすったような・surgePadPad2Mw＝やわらかい）
  surgePadHineVertigo: 139, surgePadNeverending: 140, surgePadSparkly: 141, surgePadVerbPad: 142, surgePadCrystals: 143, surgePadNewtonWasEvil: 144, surgePadStringPad: 145, surgePadMwPulsating: 146, surgePadBellPad: 147, surgePadBright: 148, surgePadFifths6: 149, surgePadClassicStrings: 150, surgePadBowed: 151, surgePadPad2Mw: 152,
  // Surge XT の鍵盤（バンク 1。surgeKeysDxEp＝FM のエレピ・surgeKeysDxTonez＝FM の明るい鍵盤・surgeKeysNanowave2Oscs＝なめらかな電子鍵盤・surgeKeysBellKeys3135＝ベルの鍵盤（1つの鍵で 1・3・5度の和音が鳴る）・surgeKeysElectricNightmares＝少し不気味な電子鍵盤・surgeKeysGluckophone＝鉄琴のような・surgeKeysFmPiano1＝FM のピアノ・surgeKeysNanowaveWithNimbus＝粒の広がる電子鍵盤・surgeKeysBellPiano＝ベルの混ざったピアノ・surgeKeysAliasGlassPiano2＝ガラスのピアノ・surgeKeysFmEPiano135＝FM エレピ（1つの鍵で 1・3・5度の和音が鳴る）・surgeKeysDizzy＝ゆれる鍵盤・surgeKeysBellKeys2156＝ベルの鍵盤（1つの鍵で 1・5・6度が鳴る）・surgeKeysLightEp＝軽いエレピ）
  surgeKeysDxEp: 153, surgeKeysDxTonez: 154, surgeKeysNanowave2Oscs: 155, surgeKeysBellKeys3135: 156, surgeKeysElectricNightmares: 157, surgeKeysGluckophone: 158, surgeKeysFmPiano1: 159, surgeKeysNanowaveWithNimbus: 160, surgeKeysBellPiano: 161, surgeKeysAliasGlassPiano2: 162, surgeKeysFmEPiano135: 163, surgeKeysDizzy: 164, surgeKeysBellKeys2156: 165, surgeKeysLightEp: 166,
  // Surge XT の和音の刻み（バンク 1。surgeChordPluckCharacter＝はじく和音・surgeChordInsideThePlace＝こもった空間の和音・surgeChordXyloChill＝木琴のようなゆるい和音・surgeChordMinorSynthPiano＝シンセのピアノ・surgeChord5thElement＝5度の力強い和音・surgeChordVisitorPlayground＝不思議な遊び場・surgeChordBellSquare2＝ベルと矩形波・surgeChordReset＝すっきりした刻み・surgeChordFreeform＝自由に動く・surgeChordHappyOldVibe＝明るく懐かしい・surgeChordQuasi＝少しゆがんだ・surgeChordCall＝呼びかけるような・surgeChordUnisonMinority＝厚いユニゾン・surgeChordMg＝太いアナログ風・surgeChordEldorado＝きらびやかな）
  surgeChordPluckCharacter: 167, surgeChordInsideThePlace: 168, surgeChordXyloChill: 169, surgeChordMinorSynthPiano: 170, surgeChord5thElement: 171, surgeChordVisitorPlayground: 172, surgeChordBellSquare2: 173, surgeChordReset: 174, surgeChordFreeform: 175, surgeChordHappyOldVibe: 176, surgeChordQuasi: 177, surgeChordCall: 178, surgeChordUnisonMinority: 179, surgeChordMg: 180, surgeChordEldorado: 181,
  // Surge XT のベース（バンク 1。surgeBassPasty＝ねばりのある太い（メイン）・surgeBassAnalogBassImaged＝アナログ風の広がるベース（メイン）・surgeBassCatBass＝うなる・surgeBassWarmSquare＝あたたかい矩形波・surgeBassEmulation＝本物のシンセベースのような・surgeBassPop＝はずむポップなベース・surgeBassModernDirtyFat＝現代的に汚れて太い）
  // 2026-11-07 プロの弦の奏法（VSCO 2 CE の録音・CC0。チェロ／ヴィオラ／ヴァイオリンの合奏を高さで受けもち）: stringsSpiccato＝短くはずむ刻み（ラウンドロビン2・強さ2層）、stringsTremolo＝細かくふるわせる長い音
  stringsSpiccato: 189, stringsTremolo: 190,
  // 2026-11-11 カワイイ・フューチャーベースの音（人間「電子系音源は Kawaii future bass 系に」「足しましょう」）。Surge XT のプリセットを録った音（バンク 1）:
  //   kfbSupersaw＝厚いスーパーソウ（和音の主役）・kfbSupersawSwell＝ゆっくり立ち上がるスーパーソウ・kfbSawStab＝短く切れるノコギリ波の和音・kfbSquarePluck＝明るい矩形波のプラック・
  //   kfbGlocken＝鉄琴・kfbMusicBox＝オルゴール・kfbBrightBells＝きらきらのベル・kfbSquareLead＝矩形波のリード・kfbSineLead＝丸い正弦波のリード・
  //   kfbFormantLead＝声のようなリード・kfbSub＝低い正弦波のベース。kawaiiFx＝かわいい効果音と電子ドラム（鍵盤ごとに別の音。tools/soundfont/build-kawaii-fx.py）
  kfbSupersaw: 191, kfbSupersawSwell: 192, kfbSawStab: 193, kfbSquarePluck: 194, kfbGlocken: 196, kfbMusicBox: 197, kfbBrightBells: 198, kfbSquareLead: 199, kfbSineLead: 200, kfbFormantLead: 201, kfbSub: 202, kawaiiFx: 203,
  // 2026-11-11 人間「ブルーアーカイブで使われてそうなの追加して」: 学園もののゲームに多い「かわいい日常の曲」と「激しい電子の戦いの曲」に使う音の種類を足した（曲そのものは まねない。Surge XT のプリセットの録音）:
  //   kfbGrowlBass＝うなるベース・kfbNeuroBass＝ねじれる暗いベース・kfbFmBass＝はじく FM のベース・kfbHoover＝うなり上がる太い音（レイヴ）・kfbHardcoreLead＝ハードコアの鋭い和音のリード・
  //   kfbRaveStab＝短いレイヴの和音・kfbChipLead＝矩形波のチップ風リード・kfbTranceLead＝はじくトランスのリード・kfbGlassEp＝ガラスのようなエレピ・kfbBoops＝ぽこぽこ鳴る FM の鍵盤・
  //   kfbCharmOrgan＝かわいいオルガン・kfbFlute＝シンセのフルート・kfbSparklePad＝きらめくパッド
  kfbGrowlBass: 204, kfbNeuroBass: 205, kfbFmBass: 206, kfbHoover: 207, kfbHardcoreLead: 208, kfbRaveStab: 209, kfbChipLead: 210, kfbTranceLead: 211, kfbGlassEp: 212, kfbBoops: 213, kfbCharmOrgan: 214, kfbFlute: 215, kfbSparklePad: 216,
  // 2026-11-11 人間「他にも可愛い日常系の音源ない？あったら追加して」: かわいい日常の曲の録音の楽器（VCSL・CC0。tools/soundfont/build-vcsl-daily.py）:
  //   ocarina＝オカリナ（A4〜C#6 の録音）・harmonica＝ハーモニカ・tubeGlock＝筒の鉄琴（高い。G6〜A7 の録音）・wineGlass＝グラスハープ・balafon＝バラフォン（木琴の仲間）・
  //   strumstick＝小さな3弦の弦楽器（ウクレレのように軽い）・toysFx＝おもちゃと小物の音（鍵盤ごとに別の音。汽笛・笛・フレクサトーン・ラチェット・ウインドチャイム・トライアングルなど）
  // 2026-11-11 人間「オカリナもフルートと同じで使う時に言います。そこら辺の音、電子って感じの音にして」→ やわらかいメロディ用の電子のリード（Surge XT を重ねて作る tools/surge/layer.py）:
  //   kfbDreamLead＝サイン波＋透き通った高い音＋オルゴールの立ち上がり・kfbWobbleLead＝ゆれる中空の音・kfbFutureSax＝電子のサックス
  kfbDreamLead: 224, kfbWobbleLead: 225, kfbFutureSax: 227,
  // 2026-11-15 人間「音の作り方も学んでプロ仕様に」: kfbSupersawWide＝厚いスーパーソウ（96本）に、1オクターブ上の JP8K スーパーソウ（500Hz より上だけ）を重ねて空気感を足した和音用
  kfbSupersawWide: 228,
  // 2026-12-03 人間「kawaiifutureベース用の音源もっと追加したい」→ Surge XT のプリセットを土台に、足りない動きを足して録った（tools/surge/kfb_more.py）:
  //   kfbPowanChord＝フィルターがポワンと開くスーパーソウの和音（ドロップの主役）
  //   kfbScoopChord＝下から3半音しゃくって入るスーパーソウの和音
  //   kfb808Slide＝音の頭で高さが落ちる 808 のベース（ドゥーン）
  //   kfbMunchkinVox＝高くてかわいい声っぽいシンセ（声なしの曲のこたえる役）
  //   kfbToyPiano＝おもちゃのピアノのような明るい音
  //   kfbDigiMallet＝電子のマレット（木琴っぽい電子の音）
  //   kfbFmBellPluck＝FM のキラッとしたベルのプラック（アルペジオの駆け上がり用）
  //   kfbWarmDrive＝あたたかくひずんだ和音（やわらかい tanh・高音は少し下げてある）
  //   kfbReverseSwell＝逆再生の和音（スーッと吸いこむ。ドロップの前に）
  //   kfbTransitionFx＝場面転換の効果音（C4＝上がる音・D4＝下がる低い音・E4＝ノイズのスウィープ・F4＝テープが止まる音）
  kfbPowanChord: 229, kfbScoopChord: 230, kfb808Slide: 231, kfbMunchkinVox: 232, kfbToyPiano: 233, kfbDigiMallet: 234, kfbFmBellPluck: 235, kfbWarmDrive: 236, kfbReverseSwell: 237, kfbTransitionFx: 238,
  // 2026-12-03 2回め 人間「これらの音源作って欲しい」（参考の画面録画8本の音をスペクトログラムで見て、近い性格の音を作った。メロディは使わない）:
  //   kfbBendSaw＝1オクターブ下から0.3秒かけて大きくしゃくり上がり、遅れてビブラートがかかるスーパーソウ
  //   kfbMellowChord＝1.5kHz より上を落とした、やわらかくこもった和音
  //   kfbDropPluck＝音の頭で1オクターブ上から一瞬で落ちる「ピュン」とした矩形波のプラック
  //   kfbCrushStab＝ビットクラッシュでざらざらにした短い和音（0.25秒で減る）
  //   kfbLaserBlip＝2オクターブ上から急に落ちる、正弦波の短い「ピッ」
  //   kfbVowelChoir＝声の「オ・ア」の山がある和音に、ゆっくりしたうねり
  //   kfbFilterDive＝明るい所から3秒かけてこもっていくスーパーソウ（1回きり）
  //   kfbSnapPluck＝カチッと短い、明るいプラック
  kfbBendSaw: 239, kfbMellowChord: 240, kfbDropPluck: 241, kfbCrushStab: 242, kfbLaserBlip: 243, kfbVowelChoir: 244, kfbFilterDive: 245, kfbSnapPluck: 246,
  // 2026-12-03 3回め 人間「更に追加できない？」:
  //   kfbChopAh＝声の「あ」を短く切ったようなチョップ（1回きり）
  //   kfbBellStack＝矩形波のベルに1オクターブ上を重ねた、きらっとしたベル
  //   kfbSquareChord＝ずらして重ねた矩形波の和音（ふくらみのある四角い音）
  //   kfbRubberBass＝ゴムのようにはずむベース
  //   kfbTalkPluck＝しゃべるように口の形が変わるプラック
  //   kfbSynthBrass＝電子のブラスの短い和音（オーケストラの金管ではない）
  //   kfbTapeBox＝テープでゆれる古いオルゴール（0.6Hz と 7Hz のゆれ・7kHz から上を落とした）
  //   kfbShimmerPad＝1オクターブ上を薄く重ねた、きらめくパッド
  //   kfbAnalogKeys＝古いアナログシンセの鍵盤
  //   kfbTransitionFx2＝場面転換の効果音2（C4＝逆再生のシンバル・D4＝共鳴しながら落ちる・E4＝打ち上がる・F4＝上がって落ちる・G4＝スローモーションのうねり・A4＝宇宙っぽいきらめき）
  kfbChopAh: 247, kfbBellStack: 248, kfbSquareChord: 249, kfbRubberBass: 250, kfbTalkPluck: 251, kfbSynthBrass: 252, kfbTapeBox: 253, kfbShimmerPad: 254, kfbAnalogKeys: 255, kfbTransitionFx2: 256,
  // 2026-12-03 4回め 人間「プロが使うような音源も欲しい」→ Dexed（DX7 の FM。音作りは自分で書いた）と Odin 2（工場出荷パッチ）を録った（tools/surge/kfb_more.py・pluginstate.py）:
  //   kfbDxTineEp＝DX7 の FM で作った電子ピアノ（14倍の変調で「チン」という芯）
  //   kfbDxGlassEp＝DX7 の FM で作った、明るいガラスの電子ピアノ
  //   kfbDxBell＝DX7 の FM で作ったベル（3.5倍の変調で金属の響き）
  //   kfbDxCrystal＝DX7 の FM で作った、ゆっくり立ち上がるきらめき
  //   kfbDxFmBass＝DX7 の FM で作ったベース（頭だけ明るく「ボン」）
  //   kfbDxPluck＝DX7 の FM で作った、短いポンというプラック
  //   kfbOdinGlassybell＝Odin 2 のガラスのベル（工場出荷パッチ Synth Glassybell）
  //   kfbOdinEtherealBells＝Odin 2 のふわっとしたベル（Ethereal Bells）
  //   kfbOdinSawPluck＝Odin 2 のノコギリ波のプラック（Saw Pluck）
  //   kfbOdinSynthwavePad＝Odin 2 のシンセウェーブのパッド（Synthwave Pad）
  //   kfbOdinFemaleAah＝Odin 2 の女声の「あー」のパッド（Female aah）
  //   kfbOdinEdmLead＝Odin 2 の EDM のリード（EDM Synth。高音は少し丸めた）
  //   kfbOdinSquareLead＝Odin 2 の矩形波のリード（Lead Square A）
  //   kfbOdinWobbleBass＝Odin 2 のうねるベース（Bass Wobble）
  //   kfbOdinToyPiano＝Odin 2 のトイピアノ（Toy Piano）
  kfbDxTineEp: 257, kfbDxGlassEp: 258, kfbDxBell: 259, kfbDxCrystal: 260, kfbDxFmBass: 261, kfbDxPluck: 262, kfbOdinGlassybell: 263, kfbOdinEtherealBells: 264, kfbOdinSawPluck: 265, kfbOdinSynthwavePad: 266, kfbOdinFemaleAah: 267, kfbOdinEdmLead: 268, kfbOdinSquareLead: 269, kfbOdinWobbleBass: 270, kfbOdinToyPiano: 272,
  //   kfbVinylFx＝レコードの効果音（数式で自作・2026-12-03）。C4 ベイビースクラッチ・D4 チャープ・E4 トランスフォーマー・F4 針を落とす・G4 針を上げる・A4 レコードが止まる・B4 フレア・C5 シャッター・D5 写真が出てくる（ジーッ）・E5 コイン・F5 缶が落ちる
  kfbVinylFx: 273,
  //   kfbHazySinePluck＝ぼやけたサインのプラック（数式で自作・2026-12-15）。サイン＋控えめな1オクターブ下・2本ユニゾン・短く減ったあとに長い余韻・ゆっくりした音程のゆれ・鳴らした直後に少し高く1秒で落ち着く
  //   kfbVelocityFallPad＝音程が落ちるパッド（数式で自作・2026-12-15）。押している間はまっすぐ、離すと0.3秒で音程が落ちる。落ち幅は強さで変わる（強さ0で約2.5半音・127で1オクターブ）。7本ユニゾンのやわらかいサイン系・のばす音。短く切ると「ヒュッ」と落ちる
  //   ※ この2つは1組。空間系の FX（残響＋広がり）と一緒に使う（hazy_lib.py の hazy_set()。2026-12-15 人間「これセットで使うようにして」）
  kfbHazySinePluck: 274, kfbVelocityFallPad: 275,
  //   kfbResoNoiseSynth＝ノイズを鳴らすシンセ（数式で自作・2026-12-15）。白いノイズを共鳴の強いローパスに通し、位置を弾いた音の高さに合わせる（息まじりの弦のような音）。空間系の FX と一緒に使う
  kfbResoNoiseSynth: 276,
  //   kfbResoNoiseHeavy＝ノイズを鳴らすシンセの重い版（2026-12-15）。1オクターブ下と上の共鳴・弦のような芯・少しの飽和で前に出る。高い音（〜A7）は上の共鳴を増やして細くならない。空間系の FX と一緒に使う
  kfbResoNoiseHeavy: 277,
  //   kfbCoreReso＝芯のあるシンセ（根本から作り直した版・2026-12-15）。のこぎり＋矩形の発振器（3本ユニゾン）を24dBのローパスに通し、3倍音あたりを少し持ち上げる。弾いた瞬間だけ明るい。息のノイズを薄く。空間系の FX と一緒に使う
  kfbCoreReso: 278,
  //   ── プロがよく使う Kawaii future bass の音 20種（数式で自作・2026-12-15 人間「プロが良く使うようなkawaiiフューチャーベースの音20種類ぐらい作って欲しいな…」）。響きは曲の中で付ける
  //   kfbProSupersaw＝広いスーパーソーの和音
  //   kfbProStab＝のこぎり＋矩形のスタブ和音（短く切る）
  //   kfbProWobble＝うねる和音（ローパスがゆっくり上下）
  //   kfbProVowelChord＝母音の和音（あ→お）
  //   kfbProChipChord＝チップチューンの和音（細い矩形・少しローファイ）
  //   kfbProSawPluck＝のこぎり波のプラック
  //   kfbProGlassPluck＝ガラスの FM プラック
  //   kfbProTriPluck＝三角波のプラック（柔らかい）
  //   kfbProMallet＝シンセのマリンバ
  //   kfbProCeleste＝チェレスタのようなベル
  //   kfbProXylo＝おもちゃの木琴
  //   kfbProEP＝Kawaii のエレピ（FM）
  //   kfbProSawLead＝明るいのこぎり波のリード
  //   kfbProSquareLead＝チップの矩形波リード
  //   kfbProVoxLead＝声のようなリード（え）
  //   kfbProPwmLead＝パルス幅が動くリード
  //   kfbProSub＝サブベース
  //   kfbProGrowl＝うなるベース（中低域）
  //   kfbProAirPad＝空気のパッド
  //   kfbProSweep＝上がっていくきらめき（ライザー・2秒）
  kfbProSupersaw: 279, kfbProStab: 280, kfbProWobble: 281, kfbProVowelChord: 282, kfbProChipChord: 283, kfbProSawPluck: 284, kfbProGlassPluck: 285, kfbProTriPluck: 286, kfbProMallet: 287, kfbProCeleste: 288, kfbProXylo: 289, kfbProEP: 290, kfbProSawLead: 291, kfbProSquareLead: 292, kfbProVoxLead: 293, kfbProPwmLead: 294, kfbProSub: 295, kfbProGrowl: 296, kfbProAirPad: 297, kfbProSweep: 298,
  // 弾き方にこたえるシンセ（2026-12-16・tools/surge/live_lead.py。人間「既存のシンセの音プロみたいに使うの無理に感じる」「曲関係なく新しいシンセを作りましょう」）
  //   kfbLiveLead＝強さで3段に音色が変わる主役（弱＝暗くやわらかい／中／強＝明るく出だしがはっきり）。段ごとに2通りの録音があり、弾くたびに少しちがう。
  //     のびている間も、7本のユニゾンの音程と明るさがゆっくり不規則にただよう（ビブラートではない）。胴の響き（850Hz・2.6kHz）は音の高さで動かない。
  //     使い方（プロのように鳴らすために）: ① noRestrike: true を付ける（「lead」には付点8分・付点4分の打ち直し＝自動のエコーが付く。これがゲームの音に聞こえる）
  //       ② volume は 0.15、大きさは gainDb で ③ 音ごとに %数字（50＝弱の段・90＝中の段・125＝強の段）か ! , で強弱を書く（段の境は強さ 38・62。dynamics: natural のとき）
  //   kfbBloomLayer＝うしろに広がる層（9本を左右いっぱいに・ゆっくり立ち上がる・暗め）。kfbLiveLead と同じ旋律を小さく重ねると、芯は真ん中・広がりは左右になる
  kfbLiveLead: 299, kfbBloomLayer: 300,
  // 弾き方にこたえるシンセをもう10種類（2026-12-16・tools/surge/live_ten.py。人間「もう10種類作って」）。使い方は kfbLiveLead と同じ（noRestrike: true・volume 0.15・%数字で段を選ぶ）
  //   kfbLiveKeys＝エレピのようなキーボード（強く弾くと出だしがうなる・のびずに減っていく）
  //   kfbLivePluck＝はじく音（強いほど明るく長い）
  //   kfbLiveBell＝ガラスのベル（左右でゆっくりうなる）
  //   kfbLivePad＝あたたかいパッド（ゆっくり立ち上がり、明るさがただよう。段は2つ・境は強さ 50）
  //   kfbLiveSuper＝和音用の厚いノコギリ波
  //   kfbLiveStab＝和音を短く打つ音
  //   kfbLiveVox＝声のようなリード（弱＝お、中＝あ、強＝あ〜え。出だしで口が開く）
  //   kfbLiveSync＝シンクのリード（するどく、出だしで音色がぐっと動く）
  //   kfbLiveBass＝シンセベース（弱＝丸い、強＝歪んでうなる）
  //   kfbLiveAir＝息のような層（音の高さのあるノイズ。主役やパッドのうしろに重ねる。段は2つ）
  kfbLiveKeys: 301, kfbLivePluck: 302, kfbLiveBell: 303, kfbLivePad: 304, kfbLiveSuper: 305, kfbLiveStab: 306, kfbLiveVox: 307, kfbLiveSync: 308, kfbLiveBass: 309, kfbLiveAir: 310,
  // Kawaii future bass の音を、弾き方にこたえる作りで10種類（2026-12-16・tools/surge/kawaii_ten.py。人間「kawaiiフューチャーベース系も10種類作りましょう」）。使い方は kfbLiveLead と同じ
  //   kfbKawaiiChord＝きらきらした広い和音（1オクターブ上も重ねる。強いほど明るく、下から少ししゃくって入る）
  //   kfbKawaiiSwell＝ふくらむ和音（弾いたあとに音量とフィルターが開いてくる。のばす和音に）
  //   kfbKawaiiPluck＝きらっとはじく音（上のオクターブがきらめく。短い）
  //   kfbKawaiiMusicBox＝オルゴール（強いほどきらっと）
  //   kfbKawaiiChop＝声の切れはし（「や」。口が「い→あ」と動いて短く消える）
  //   kfbKawaiiLead＝まるくて明るい主役（正弦波の芯＋ノコギリ波。上からほんの少し落ちて入る）
  //   kfbKawaiiSparkle＝きらきら（1音ごとに高い粒がいくつか散る。弾くたびに散り方がちがう）
  //   kfbKawaiiSub＝サブベース（正弦波。強いほど倍音が増える。出だしだけ高い所から落ちてはずむ）
  //   kfbKawaiiPad＝透明なパッド（倍音がそれぞれゆっくり出入りする＋空気。段は2つ・境は強さ 50）
  //   kfbKawaiiGrowl＝うなるベース（口の形が「お→あ→え」と動く。強いほど大きく動いて歪む）
  kfbKawaiiChord: 311, kfbKawaiiSwell: 312, kfbKawaiiPluck: 313, kfbKawaiiMusicBox: 314, kfbKawaiiChop: 315, kfbKawaiiLead: 316, kfbKawaiiSparkle: 317, kfbKawaiiSub: 318, kfbKawaiiPad: 319, kfbKawaiiGrowl: 320,
  // Kawaii future bass の音をさらに10種類（2026-12-16・tools/surge/kawaii_ten2.py。人間「もう10種類作りましょう」）
  //   kfbKawaiiBend＝音程が下から曲がって入る和音（future bass の看板。強いほど大きく曲がる）
  //   kfbKawaiiCelesta＝チェレスタ（やわらかいハンマーの金属の板。まるくて甘い）
  //   kfbKawaiiToyPiano＝トイピアノ（金属の棒。少し調子っぱずれで、かちっと鳴る）
  //   kfbKawaiiVoxPad＝声のパッド（「あー」。口の形がゆっくり動く。段は2つ・境は強さ 50）
  //   kfbKawaiiChopNa＝声の切れはし「な」（鼻にかかった音から口が開く）
  //   kfbKawaiiBrightLead＝明るく厚い主役（5本のノコギリ波＋1オクターブ上）
  //   kfbKawaiiBellPad＝ベルが鳴って、パッドがのこる音
  //   kfbKawaiiStar＝流れ星（高い粒が上から下へ、左右に流れる。オクターブと5度だけ）
  //   kfbKawaiiPluckBass＝はじくベース（出だしでフィルターが開いてすぐ閉じる。はずむ）
  //   kfbKawaiiHum＝鼻歌のような主役（「ん〜」。やわらかい）
  kfbKawaiiBend: 321, kfbKawaiiCelesta: 322, kfbKawaiiToyPiano: 323, kfbKawaiiVoxPad: 324, kfbKawaiiChopNa: 325, kfbKawaiiBrightLead: 326, kfbKawaiiBellPad: 327, kfbKawaiiStar: 328, kfbKawaiiPluckBass: 329, kfbKawaiiHum: 330,
  // この曲だけの効果音（2026-12-16・tools/surge/sticker_fx.py。ナガ「はなまる係」）: シールをはがす音（C4）・貼る音（D4＝2回おさえる／E4＝1回）
  kfbStickerFx: 331,
  // この曲だけの効果音（2026-12-17・tools/surge/rain_pin_fx.py。「ぬれた導火線」）: 雨（C4）・ピンを抜く音（D4）・火花が走る音（E4）
  kfbRainPinFx: 332,
  kfbParfaitFx: 333,   // 2026-12-17 ティア「うろこ色のパフェ」: C4 グラスの「チン」・D4 お皿の「トン」・E4 竜の声・F4 ろうそくを吹き消す息（tools/surge/parfait_teacher_fx.py）
  kfbTeacherFx: 334,   // 2026-12-17 マルチャーナ「赤ペンの子守歌」: C4 ドローンの羽音・D4 赤ペンの「キュッ」・E4 カーテン・F4 あかりを消す「カチ」・G4 ドローンが下りる
  kfbGlassFx: 335,     // 2026-12-17 ラプラス「窓から来た朝」: C4 窓ガラスが割れる・C#4 から上 ガラスのかけら（弾いた音の高さ。D5 が元）（tools/surge/glass_fx.py）
  kfbVillainFx: 336,   // 2026-12-17 ドレイク「わるものの言いわけ」: C4 マントがひるがえる「ばさっ」・D4 指を鳴らす「ぱちん」（tools/surge/villain_fx.py）
  kfbRavenFx: 337,     // 2026-12-18 ハラン「種火のゆくえ」: C4 黒い鳥が飛び立つ羽音・D4 鎌をふる「ひゅっ」・E4 遠ざかる羽音（tools/surge/raven_fx.py）
  kfbKeyFx: 338,       // 2026-12-18 イサベル「消印のない恋」: C4 鍵が開く「カチャリ」・D4 鍵のゆれ・E4 絵はがきをなでる紙の音（tools/surge/key_fx.py）
  kfbShieldFx: 339,    // 2026-12-18 ノア「強がりバリア」: C4 盾に当たる「ガンッ」・D4 盾のひび・E4 モニターの「ピッ」（tools/surge/shield_fx.py）
  kfbSlipFx: 340,      // 2026-12-19 ゆにさん「へなちょこヒロイン」: C4 すべる「つるっ」・D4 クッションに落ちる「ぽすっ」・E4 星の「きらん」（tools/surge/slip_fx.py）
  kfbGlitterPluck: 341, // 2026-12-19 一から作ったキラキラしたプラック（ガラスのベル＋ぴんと鳴るのこぎり＋1オクターブ上の尾。tools/surge/glitter_set.py）
  kfbSodaFx: 344,      // 2026-12-20 える姉さんの2曲: C4 炭酸の泡「しゅわ」・D4 氷「からん」・E4 鉄板「じゅう」・F4 グラスを置く「ことん」（tools/surge/soda_fx.py）
  kfbHardKick: 345,    // 2026-12-20 電子音楽系・ロックと電子の混ざり（tools/surge/hard_set.py）: 音程のあるキック（尾が長い）。鳴らす音の高さ＝尾の音程
  kfbPunchKick: 346,   // 音程のあるキック（尾が短い・速い曲用）
  kfbTailBass: 347,    // キックの尾と同じ音色の、のばせる低音（裏のベース）
  kfbHardLead: 348,    // 厚いノコギリ波のリード（7本）
  kfbAnthemSaw: 349,   // 広がる和音用のノコギリ波（9本）
  kfbHardFx: 350,      // C4 雑音の上昇・D4 下降・E4 低い一撃・F4 逆回しシンバル・G4 駆け上がるスイープ・A4 止まる音・B4 細かく切れる音・C5 低い音が落ちる
  kfbDarkWide: 351,    // 参考1の「のばす和音」に合わせた、左右にとても広い・こもったノコギリ波の和音（tools/surge/hard_set.py）
  kfbTriLead: 352,     // 参考1の「リード」に合わせた、三角波に近い丸いリード（速い分散和音・駆け上がり向き）
  kfbPulsePluck: 353,  // 参考1のリードを1音ずつ調べ直した音: ほぼ矩形波＋急なローパス（出だしだけ明るい）。16分の跳ねる分散和音用（B4〜C#7）
  kfbSharpKick: 354,   // 音程のあるキックの鋭い版（音程が速く落ちる・出だしのカチッ・こもりをけずる。人間「キックもっと鋭い音源を」）
  kfbNumVoiceA: 355,   // 数字だけで作った人間っぽい声「あー」（声帯のパルス＋息＋5つのフォルマント。tools/surge/num_voice.py）
  kfbNumVoiceU: 356,   // 同じ作りの「うー」
  kfbSawKeys: 357,     // 明るいノコギリ波の鍵盤の和音（弾いた瞬間が明るく、落ちついてのびる。人間「ソウがもっと明るくてキーボードに近い感じの和音」）
  kfbPulseGlide: 358,  // 353 を参考1のリードに近づけた版（やわらかい入り・音が重なってなめらかにつながる・下の層なし。353 は残す）
  kfbTwinSquare: 360,  // 参考の録音7（2026-12-26 人間「これ分析して音源つくって」）ののびるリード: 1オクターブちがいの四角い波を2つ重ねた音。書く高さ＝下の音。ゆれなし・まん中・のびているあいだ小さくならない（tools/surge/ref7_set.py）
  martinGuitar: 359,  // 録音のアコギ（2026-12-21・Martin HD-28 のスチール弦を1音ずつ。Jeff Learman・CC0）。楽器は lead か guitar（amp なし）で、弦ごとに鳴らす
  kfbBoltFx: 343,      // 2026-12-19 ウンファ「鉄の子守歌」: C4 銃のボルトを引いて戻す「ガチャ・カシャ」・D4 手紙を開く音・E4 遠くで金属が鳴る「キン」（tools/surge/bolt_fx.py）
  kfbGlitterChord: 342, // 2026-12-19 一から作ったキラキラした和音のスタブ（7本ずらしたのこぎり＋鳴らした瞬間のベル。tools/surge/glitter_set.py）
  ocarina: 217, harmonica: 218, tubeGlock: 219, wineGlass: 220, balafon: 221, strumstick: 222, toysFx: 223,
  surgeBassPasty: 182, surgeBassAnalogBassImaged: 183, surgeBassCatBass: 184, surgeBassWarmSquare: 185, surgeBassEmulation: 186, surgeBassPop: 187, surgeBassModernDirtyFat: 188,
  // Surge XT のプラック（128 以上＝バンク 1。surgePopcorn＝ポップコーンのようにはじける・surgeBell1＝澄んだベル・surgeGuzheng＝箏（こと）のような弦・surgeRetroWave＝80年代風のきらめき・surgeConvex＝丸く太い・surgeWoody＝木をたたいたような・surgeFantasyBell＝幻想的なベル・surgeNicePluck＝素直で明るい・surgeWaveguide＝弦をはじいたような・surgeFriendly＝やさしい・surgeMixedFeelings＝少し切ない）
  surgePopcorn: 128, surgeBell1: 129, surgeGuzheng: 130, surgeRetroWave: 131, surgeConvex: 132, surgeWoody: 133, surgeFantasyBell: 134, surgeNicePluck: 135, surgeWaveguide: 136, surgeFriendly: 137, surgeMixedFeelings: 138,
  iceRain: 96, soundtrack: 97, crystal: 98, atmosphere: 99, brightness: 100, goblin: 101, echoDrops: 102, starTheme: 103,
};

// 2026-12-30 プロ音源（見本帳の番号つき）: "pro79" のように「pro＋見本帳の番号」で書く（番号と名前は src/audio/pro-sounds.json。ドラムは patch ではなく、書き出しの --drums pro-1 で選ぶ）
for (const p of proSounds as { no: number; program: number | null }[]) if (p.program !== null) SYNTH_PATCHES[`pro${p.no}`] = p.program;

/** 録音のオーケストラ音源（orchestra.sf3）が鳴らす patch。使うと、書き出しで自動的にオーケストラ音源が選ばれる。 */
export const ORCHESTRA_PATCHES: string[] = ["violin", "viola", "cello", "contrabass", "pizzicato", "timpani", "stringEnsemble", "slowStrings", "trumpet", "trombone", "tuba", "horn", "brassSection", "oboe", "bassoon", "clarinet", "piccolo", "flute", "glockenspiel", "marimba", "churchOrgan", "reedOrgan", "rotoTom", "cannonTom", "inchTom", "kickTrigger", "impactHit"];

type PartSectionSpecJson = Partial<Record<SectionKind, number | boolean | { gain?: number; octave?: number }>>;
/**
 * AIソング形式の amp 名 → 同梱のNAMモデル。
 * namDD＝トランジスタのハイゲインアンプ（デスメタル・ラウド向け。Dark Days のキャプチャ、CC BY 4.0・クレジット必要）。アンプだけなので ampCabIr でキャビネットIRを必ず通す。
 */
const NAM_AMPS = {
  namA: "builtin:highgain-a", namB: "builtin:highgain-b", namDD: "builtin:darkdays-ss",
  // 2026-10-21 マーシャル JVM410H（OD1・ゲイン4・トーン5）の録音データ（CC BY 4.0）から、この作曲ソフトで学習したモデル。アンプだけなので ampCabIr を通す
  namJVM: "builtin:jvm-g4",
  // 2026-11-07 人間「ジャンって歪ませた時の音が、綺麗な歪みじゃない」: 同じ JVM410H（OD1）のゲイン2の録音から学習した、浅めの歪み（和音のかき鳴らし向け）
  namJVM2: "builtin:jvm-g2",
  // 2026-10-23 人間「リードギターの音が気になってしょうがない。prs の音源とかないかな」: PRS Archon の NAM（TONE3000、T3K 規約）。
  //   手元だけに置く（assets-src/nam-local/。再配布できないので git に入れない）。無い環境では namJVM の代わりに鳴る（下の NAM_FALLBACK）
  namArchonL1: "local:archon-lead1", namArchonL2: "local:archon-lead2", namArchonL3: "local:archon-lead3",
  namArchonC2: "local:archon-clean2", namArchonBoost: "local:archon-mk2-boost",
} as const;
/**
 * 2026-10-20 人間「他の物で代用しましょう」: Kay 703 の NAM（namKay3〜10）は、入手元（TONE3000）の利用規約が再配布・商用配布を禁止しているため外した。
 * 古い曲が読めるよう、同じくらいの歪みの深さのアンプへ置きかえる（docs/decisions.md）。
 */
const NAM_AMP_REDIRECT: Record<string, string> = { namKay3: "blues", namKay5: "crunch", namKay7: "lead", namKay10: "loudrock" };
type AiNamAmp = keyof typeof NAM_AMPS;
const NAM_AMP_KEYS = Object.keys(NAM_AMPS) as AiNamAmp[];
export interface AiFx extends Omit<FxSpec, "type"> {
  type: string;
  /** delay／pingpong: 間隔を拍で書く（bpm から ms に直す）。 */
  beats?: number;
}

export interface AiPart extends RhythmPartFields, AiPartExtras, AiPartJpop {
  /** 楽器（AI_INSTRUMENTS のキー）。 */
  instrument: Instrument;
  /** パートの名前（メロディ・ハモリ・ベースなど。表示用）。 */
  role: string;
  /** kick のパートだけ。true か "punch"／"tack"／"knock" を書くと、キックと同じリズムで、打撃音の層（バスドラのトリガー）を重ねる。tack＝高域のカチッだけ（メタル）、punch＝低い胴つき、knock＝木と皮の中域。triggerVolume＝層の音量（既定は kick の 0.6倍）。 */
  trigger?: boolean | "punch" | "tack" | "knock";
  triggerVolume?: number;
  /** 音量 0〜0.4 くらい。 */
  volume: number;
  /** 左右の位置 -1（左）〜1（右）。 */
  pan: number;
  /** Surge XT のシンセで直接鳴らす（2026-12-19 人間「作曲ソフトに surge つなげて」）。書き出しのときに tools/surge/surgelive.py が音符を弾いた音（録音トラック）になる。patch・params・mods・sync・gain・human_ms・tail。パートの fx は使えない。 */
  surge?: { patch?: string; params?: Record<string, number | string>; mods?: [string, string, number][]; sync?: Record<string, string>; gain?: number; human_ms?: number; tail?: number };
  /** 音の伸び（鳴らす長さの倍率 0.2〜3。省略は1。小さいと歯切れよく、大きいと次の音まで余韻が重なる）。ドラムでは使わない。 */
  sustain?: number;
  /** 単音の楽器として弾く（2026-10-23）: 次の音が鳴ったら前の音を止める（sustain で伸ばした音が次の音に重ならない）。
   *  歪んだリードギターで音が重なると、2つの音が歪みの中でぶつかって濁る（人間「高音に近づけるときと、高音から下げて音が重なってるときに濁る」）。
   *  休符の前の音は、次の音の頭まで（sustain の長さまで）伸びるので、余韻は残る。 */
  mono?: boolean;
  /** シンセの音色（SYNTH_PATCHES のキー）。指定すると、楽器の音のかわりにこのシンセ音で鳴る。 */
  patch?: string;
  /** タイミングのずれ（拍。-0.1〜0.1）。+＝あと乗り（スネア・バックビート）、-＝前のめり（ハイハット・刻み）。省略は0。 */
  push?: number;
  /** 小節ごとの音量の倍率（1小節め・2小節め…の順。足りない小節は1）。曲全体の強弱（緩急）の曲線を、パートごとに書く。例 [0.7,0.7,0.8,0.8,0.9,0.9,1,1]。 */
  barGain?: number[];
  /** 残響の送り量（0〜1）。省略は楽器ごとの標準。録音音源（real版）で効く。 */
  reverb?: number;
  /** コーラス（広がりの揺らぎ）の量（0〜1）。省略は標準。real版で効く。 */
  chorus?: number;
  /** true なら、主旋律のエコー（同じ音を0.75拍後・1.5拍後に小さく鳴らし直す）をしない。伸ばした音が途中で弱まらない。リード・ギターで使う。 */
  noRestrike?: boolean;
  /** エフェクター（アンプのあとに、書いた順につながる）。例: [{"type":"delay","beats":0.75,"mix":0.2},{"type":"reverb","mix":0.15}]。種類は fx-chain.ts の FX_TYPES。delay／pingpong は ms の代わりに beats（テンポ連動）でもよい。 */
  fx?: AiFx[];
  /** 音量の上乗せ（dB。-12〜+18、既定0）。volume は 0.22 あたりで頭打ち（ベロシティが最大）になるので、リードをもっと前に出したいときはこれを使う。 */
  gainDb?: number;
  /** 音の明るさ（-1〜0.5）。マイナスで高域を丸く。0が標準。real版で効く。 */
  bright?: number;
  /** キックに合わせた音量の凹みの深さ（0〜1。サイドチェイン風）。ベース・ギター・パッド向け。real版で効く。 */
  duck?: number;
  /** フレーズの山（拍。2〜32）。この長さごとに、出だしをやや弱く→山で強く→終わりを引く強弱をつける（歌うような表情）。ドラムでは使わない。 */
  phrase?: number;
  /** アンプ（ギター・ベース向け）。"auto" なら曲の音色から自動。 */
  /** namA／namB／namDD／namJVM のとき、NAM（学習式）アンプへの入力の大きさ（0〜2、既定1。小さいほど歪みが浅い）。 */
  ampDrive?: number;
  /** namA／namB／namDD／namJVM のとき、出力の大きさの倍率（0〜1.5、既定1）。 */
  ampLevel?: number;
  /** namA／namB／namDD／namJVM のとき、高音の量（dB。-12〜+6、既定0。マイナスで丸く）。 */
  ampTone?: number;
  /** namA／namB／namDD／namJVM のとき、キャビネットの箱（closed/open/dark/bright）。 */
  ampCab?: string;
  /** 録音のキャビネットIRの名前（作曲ソフトのみ。例 "dfc-axhom"）。"none" で外す。省略すると歪み系のアンプは標準の IR を通す。
   *  2026-10-22: 4x12（V30）の "eg-412-v30-dyn"（ダイナミックマイク）・"eg-412-v30-cond"（コンデンサー）・"eg-412-v30-rib"（リボン）・"eg-412-v30-mix"（dyn＋rib）。EG-IPT（CC BY 4.0）の DI とマイク録音から計算した IR */
  ampCabIr?: string;
  /** ギターの音色プリセットの名前（guitar-tones.ts。例 "warm-lead-a"・"warm-lead-b"）。アンプ・歪み・キャビネット・残響・ディレイをまとめて入れる。パートに書いた項目が優先。 */
  guitarTone?: string;
  amp: AiNamAmp | "auto" | "direct" | "clean" | "overdrive" | "distortion" | "metal" | "prs" | "jazz" | "blues" | "funk" | "crunch" | "hardrock" | "punk" | "fuzz" | "shoegaze" | "lofi" | "retro8bit" | "radio" | "loudmetal" | "loudrock" | "delicate" | "crystal" | "lead" | "modernHigh" | "sparkleClean" | "jpopClean" | "bassSplit" | "bassGrind" | KeysAmpType;
  /** セクションごとの出し入れ。{ intro: 0, verse: 0.6, chorus: 1, solo: { gain: 1, octave: 1 } }。数字＝音量の倍率（0＝休み）、octave＝オクターブずらし。書かなかったセクションは1。曲の sections（または scene）が必要。 */
  sections?: PartSectionSpecJson;
  /** false にすると、modulate（転調）でこのパートを上げない。 */
  modulate?: boolean;
  /** 主題を置く。{ "id": "akari", "at": "chorus", "transform": ["diminish"], "repeat": 2 }（配列で複数も可）。at は小節番号か "chorus"・"chorus2"。台帳は docs/sound/data/motifs.json。 */
  motif?: unknown;
  /** true にすると、stopBeat・break1bar などの「全員止まる」つなぎでもこのパートは止めない（持続音など）。 */
  keepBreak?: boolean;
  /**
   * 音の並び。「音名:拍」を空白でくぎる（例 "E5:1 D5:0.5 R:0.5 C5:2"）。R は休み。
   * ドラム（kick/snare/hihat/crash/tom）は音名のかわりに x（打つ）か R（休み）。
   * 曲の長さより短いときは、くり返して埋める（ドラムの型やリフを短く書ける）。長いときは切る。
   */
  notes: string;
}

export interface AiSong extends RhythmSongFields, AiSongExtras, AiSongJpop {
  title: string;
  /** どんな曲か（1〜2文。日本語）。 */
  description: string;
  bpm: number;
  /** 1小節の拍の数（2〜12の整数。4分音符を1拍と数える。5・9・11なども使える）。 */
  beats: number;
  /** 小節の中のまとまり（拍の数の並び。合計が beats。例 7拍子は [2,2,3]）か "auto"。自動伴奏のドラムが、まとまりの頭にキック・スネア・ハットの強拍を置く。 */
  grouping?: number[] | "auto";
  /** コード進行（例 "Am F C G"）。伴奏とくり返しの長さの基準になる。 */
  chords: string;
  barsPerChord: 1 | 2;
  /** 進行をくり返す回数（曲の長さ = コードの数 × barsPerChord × repeats 小節）。 */
  repeats: number;
  /** true なら、コード進行から自動の伴奏（ドラム・ベース・ギター・ピアノ・弦）を足す。 */
  autoAccompaniment: boolean;
  /** 自動の伴奏の雰囲気。 */
  feel: NewSongFeel;
  /** ゴーストノート（弱い音）の量 0〜1。funk・hiphop・dnb などのスネアとベースに足す。省略はジャンルの標準。human を指定していれば、それに合わせて増える。 */
  ghostDensity?: number;
  /** true なら、rock・pop・ballad のベースも4・8小節目の最後に次の根音へ近づく音を置く（省略は置かない。新しいジャンルの feel は常に置く）。 */
  bassApproach?: boolean;
  /** true なら、sections でセクションごとにベースの密度を変える（Aメロ＝4分、サビ＝8分の裏をオクターブ、終わり＝根音1音。省略は変えない）。 */
  bassDensity?: boolean;
  /** ジャンル名（drum-genres.ts: rock・hardrock・punk・metal・pop・jpop・vocaloid・ballad・jazz・funk・rnb・hiphop・trap・house・disco・dnb・dubstep・reggae・bossa・dembow・field・battle・boss）。書くと drumMix（と、swing・human が未指定なら標準値）をそのジャンルの推奨値で補う。drumMix を自分で書いた太鼓はそちらが優先。 */
  drumGenre?: string;
  /** ギターの音色の方向。 */
  tone: "rock" | "metal" | "prs";
  /** 裏拍を遅らせる量（0〜1。省略は0）。ジャズ・ブルース・ヒップホップ・ファンクのノリに。 */
  swing?: number;
  /** true なら、lead をシンセリード、pad をシンセパッドの音色にする（省略は false＝lead はフルート、pad は合唱に近い生楽器寄りの音色）。ダンス・電子音楽向け。 */
  synth?: boolean;
  /** 歪みギター（distGuitar）を歪ませる前の録音（DI）で鳴らす（emily＝太いハムバッカー／fsbs＝明るいシングル）。学習式アンプ（namA・namB）と組み合わせる。作曲ソフトのみ。 */
  diGuitar?: "emily" | "fsbs";
  /** true なら、曲の最初の1/8（最大4小節）を小さく始めて上げ、真ん中あたりで一度引いて戻す（曲の起伏。省略は false）。 */
  dynamics?: boolean | "natural";
  /** 人間らしさ（0〜1）。打ち込みらしい機械的な正確さをくずす（タイミング・強さ・音の長さ・音量の山・音程のわずかなずれ、バンド全体の走りと溜め）。0.3〜0.6が自然。録音音源で効く。 */
  human?: number;
  /** スネアの音程（半音。-6〜6。マイナスで低く）。録音音源で効く。 */
  snareTune?: number;
  /** false にすると、ギターの長い音に自動でかかる「下から持ち上げて入る」しゃくりを止める。 */
  autoScoop?: boolean;
  /** false なら、ギター類の自動の揺れ（自動ビブラート・音量のふくらみ・音ごとの音程のずれ）を付けない（Score.guitarWobble）。 */
  guitarWobble?: boolean;
  /** true なら、自動のエコーを止める合図を動かさない、2026-12-23 より前の鳴り方にする（のばしている音が 1.75拍で止まり、短い音も長さがずれることがある。Score.echoCut）。 */
  echoCut?: boolean;
  /** ミキサーの決まりの版（Score.mixRules）。新しく作る曲には 2 を書く: 音量（gainDb）が残響の送りにも効き、重ねの音もエフェクターと音量を通る。省略は、前の決まり。 */
  mixRules?: number;
  /** ドラムの太鼓ごとのミックス。{ hat: { level: 0.7, pan: -0.4 }, snare: { reverb: 0.3 } } のように。level＝音量の倍率（1が標準）、pan＝左右、reverb＝残響の送り（0〜1）。real版で効く。 */
  drumMix?: Partial<Record<"kick" | "snare" | "hat" | "tom" | "crash", { level?: number; pan?: number; reverb?: number; spread?: number; tune?: number }>>;
  /** false にすると、sections の場面の変わり目にドラムのおかず（フィル）を自動で入れない（省略は入れる）。 */
  fills?: boolean;
  /** 自動の伴奏のセクション編曲。"auto"（定番の構成）か、{kind, bars} の並び。autoAccompaniment が true のときだけ効く。 */
  sections?: "auto" | { kind: SectionKind; bars: number; from?: Transition; crash?: boolean | number; add?: string[]; gain?: number }[];
  /** 場面プリセット（town・village・field・battle・boss・finalBoss・castle・dungeon・shrine・mystery・sad・inn・fanfare・title・ending）。書かなかった項目（sections・feel・tone・dynamics・layers・energy・crashAt・modulate など）の既定値が入る。 */
  scene?: string;
  /** 種類ごとに鳴らす群を上書き。{ verse: ["kick","bass","keys"], chorus: { groups: [...], from: 1, to: 1 } }。群: kick hat snare bass keys guitar strings pad brass perc。 */
  layers?: Partial<Record<SectionKind, string[] | { groups?: string[]; from?: number; to?: number; accentFirst?: boolean; hold?: boolean; crash?: boolean; peel?: boolean | number }>>;
  /** true なら、同じ種類の2回目以降のセクションに楽器を1つ足して少し強くする（2回目は1つ足して1つ変える）。 */
  occurrence?: boolean;
  /** セクション順の強さ（1〜10）か曲線の名前（mountain・twoPeaks・valley・stairs・flat・bigValley）。群の数と強さを自動で決める。 */
  energy?: number[] | string;
  /** energy で群を足していく優先順（省略は kick・bass・hat・keys・snare・guitar・strings）。 */
  energyOrder?: string[];
  /** クラッシュを置くセクションの種類。"last"＝最後のサビ／ドロップを強く、"afterBridge"＝Cメロのあとの頭。省略は ["chorus","drop"]。 */
  crashAt?: string[];
  /** 後半の転調。{ atBar: 33, semitones: 1 } か { at: "lastChorus", semitones: 2 }。自動伴奏と手書きパート（ドラム以外）の両方が上がる。 */
  modulate?: Modulate;
  /** セクションごとのコード進行（{ verse: "C Am F G", chorus: "F G Em Am" }。2回目の同じ種類は verse2 のように書ける）。sections を配列で書いたときだけ効く。 */
  sectionChords?: Record<string, string>;
  /** ループの最後の小節のコードを置き換える（dominant＝V7、deceptive＝vi か ♭VI）。 */
  loopTail?: "deceptive" | "dominant";
  /** 形式の略記（"AABA"・"ABAC"・"rondo"・"blues12"・"sawtooth" など、または { pattern, unit, kinds, bars, chords, key, quickChange, laps }）。sections と sectionChords の土台を作る（form-helper.ts）。 */
  form?: string | { pattern: string; unit?: number; bars?: Record<string, number>; kinds?: Record<string, string>; chords?: Record<string, string>; key?: string; minor?: boolean; quickChange?: boolean; laps?: number };
  /** 曲全体を2〜4周分に展開する（"auto" は scene の標準）。2周目以降の差は lap2・lap3・lap4（laps.ts）。 */
  laps?: number | "auto";
  lap2?: Record<string, unknown>;
  lap3?: Record<string, unknown>;
  lap4?: Record<string, unknown>;
  /** 曲の用途（2026-10-25）。省略・"song"＝ふつうの曲（既定）。"game"＝ゲームの曲（ループの継ぎ目の検査などが働く）。 */
  use?: "song" | "game";
  /** ゲームのループ曲の印。true／"seamless" で継ぎ目の検査（checkLoop）が働く。{ startBar, endBar } は導入を1回だけ鳴らして、その範囲をくり返す（情報だけ。Score.meta.loop に残る）。 */
  loop?: true | "seamless" | { startBar: number; endBar: number };
  /** 導入の型（I1〜I10）と終わりの型（E1〜E10）。直前の曲と同じ型だと注意が出る（form-structure-guide.md §6・§7）。 */
  introType?: string;
  outroType?: string;
  /** ボス戦の段階表。[{ id, startBar, endBar, hpBelow }]。HPが hpBelow を下回ったらその小節範囲をループする（Score.meta.bossPhases）。 */
  bossPhases?: { id?: string; startBar: number; endBar?: number; hpBelow?: number }[];
  /** 使った主題のID（docs/sound/data/motifs.json）。parts[].motif を使うと自動で入る。 */
  motifs?: string[];
  /** AIが書くパート（メロディ・対旋律・ベースライン・ドラムなど）。 */
  parts: AiPart[];
}

/** AIが使える楽器（キー → 説明）。 */
export const AI_INSTRUMENTS: Record<string, string> = {
  kick: "バスドラム（ドラム）", snare: "スネア（ドラム）", hihat: "ハイハット（ドラム）", crash: "クラッシュシンバル（ドラム）", tom: "タム（ドラム）",
  bass: "エレキベース（E1〜G3）", slap: "スラップベース（E1〜G3）", sub808: "808の重低音（C1〜C3）",
  guitar: "クリーンギター（E2〜E5）", crunch: "クランチギター（E2〜E5）", distGuitar: "ディストーションギター・刻み（E2〜E4。7弦・8弦の低いチューニングは F1 まで。8弦の単音の刻みは powerChord:false）", leadGuitar: "リードギター・ソロ（E3〜E6）", echoGuitar: "エコーギター（E3〜E6）",
  piano: "ピアノ（A0〜C8）", keys: "エレピ（C2〜C6）", harpsichord: "チェンバロ（C2〜C6）", strings: "弦楽（C2〜C7）", pad: "パッド（C2〜C6）", choir: "合唱（C3〜C6）", brass: "ブラス（E2〜C6）", lead: "シンセリード（C3〜C7）", bell: "鐘（C4〜C7）",
  sitar: "シタール（C3〜C6。インド風の撥弦。ドローンと旋律に）", koto: "琴（C3〜C6。和風の撥弦）", shamisen: "三味線（C3〜C6。歯切れのよい和の撥弦）", banjo: "バンジョー（C3〜C6）", harp: "ハープ（C2〜C7。分散和音に）", kalimba: "カリンバ（C4〜C7。やさしい指ピアノ）",
  fmBell: "FMのベル（C3〜C7。金属的で長く響く非整数倍音。鐘・きらめき・場面の合図に）", fmEpiano: "FMのエレピ（C2〜C6。すっきり丸い電気ピアノ。コード・アルペジオに）", drawbarOrgan: "ドローバーオルガン（C2〜C6。持続する厚い音。賛美歌・教会・ロック）", unisonSaw: "ユニゾンのノコギリ波（C2〜C6。5本重ねのぶ厚いシンセ。サビ・コードの厚み・リードに）",
  cajon: "カホン（箱の打楽器。録音の音。鍵盤で打ち方を選ぶ: A2〜C#3＝低音（ベース。中央を手のひらで）・D3〜D#3＝トーン（中くらい）・E3〜G3＝スラップ（縁を指で、高く鋭い）。音程は変わらない。強さ（velocity）で音色も変わる。アコースティック・ボサノバ・カフェ・弾き語りに。ドラムのかわりに、低音＝キック、スラップ＝スネアの位置で）",
  rotoTom: "ロートタム（F1〜C4。録音のタム（Muldjord Kit）を元に、打った直後に音が少し上がって落ちる動きと長めの響きをつけた音。鍵盤の高さ＝太鼓の基本の高さ。F2＝18インチ〜B3＝6インチ）", cannonTom: "キャノンタム（F1〜C4。録音のタムを元に、余韻を短く・高域をやや丸く・少し低くした筒状の太鼓の音。高さはロートタムと同じ表）", kickTrigger: "バスドラのトリガー（打撃音の層。キックと同じリズムで重ねる。鍵盤で種類を選ぶ: C1〜B1＝punch 低い胴＋カチッ／C2〜B2＝tack 高域のカチッだけ／C3〜B3＝knock 木と皮の中域の「ドン」。音程は付かない。ふつうは kick のパートに trigger を書く）", impactHit: "インパクト（E1〜C4。映画の「ドン！」。割れる打音・音程が落ちる低音・長い残響。場面の変わり目・サビ頭・ボスの登場に。鍵盤＝胴鳴りの高さ）", inchTom: "インチ違いのタム（F1〜C4。録音のタム（強さ4層）の音程をずらして使う。大きいほど低く、太く、長く響く。F2＝18インチ・A2＝16・C3＝14・D#3＝12・F3＝10・A3＝8・B3＝6）",
  xylophone: "木琴・シロフォン（C4〜C7。録音（VCSL）。乾いた短い木の音。速い分散和音・合いの手・コミカル・森や村）", glockenspiel: "鉄琴・グロッケン（G5〜C8。録音（VCSL）。高く澄んで長く残る金属の音。きらめき・旋律の重ね・夢・雪）", accordion: "アコーディオン（F3〜C6。録音（FreePats の Hohner）。息の長いリード。和音の伸ばし・ワルツの伴奏・旋律。ケルト・フランス・タンゴ・港町）",
  panflute: "パンフルート（C4〜C7。息の音の入った民族風の笛）", shakuhachi: "尺八（C4〜C6。和風の息の笛）", ocarina: "オカリナ（C4〜C7。素朴な笛）", fiddle: "フィドル（G3〜E6。民謡風の擦弦）", bagpipe: "バグパイプ（A3〜A5。ドローン向きのリード）",
};
const DRUMS = new Set(["kick", "snare", "hihat", "crash", "tom"]);
/** AIソング形式で使えるアンプの名前（`AI_SONG_SCHEMA` の amp と同じ）。 */
/** アンプの前の段（ゲート・ブースト）。2026-10-20 */
function ampStages(p: AiPart): Pick<AmpSetting, "gate" | "tight" | "gateHz" | "tightHz"> {
  return {
    ...(Number(p.ampGateHz) > 0 ? { gateHz: Math.max(150, Math.min(4000, Number(p.ampGateHz))) } : {}),
    ...(Number(p.ampTightHz) > 0 ? { tightHz: Math.max(60, Math.min(400, Number(p.ampTightHz))) } : {}),
    ...(Number(p.ampGate) > 0 ? { gate: Math.min(60, Number(p.ampGate)) } : {}),
    ...(Number(p.ampTight) > 0 ? { tight: Math.min(1, Number(p.ampTight)) } : {}),
  };
}
const AI_AMPS = new Set([...NAM_AMP_KEYS, "auto", "direct", "clean", "overdrive", "distortion", "metal", "prs", "jazz", "blues", "funk", "crunch", "hardrock", "punk", "fuzz", "shoegaze", "lofi", "retro8bit", "radio", "loudmetal", "loudrock", "delicate", "crystal", "lead", "modernHigh", "sparkleClean", "jpopClean", "bassSplit", "bassGrind", ...KEYS_AMP_TYPES]);

/** 構造化出力（JSONスキーマ）。 */
export const AI_SONG_SCHEMA = {
  type: "object",
  additionalProperties: false,
  required: ["title", "description", "bpm", "beats", "chords", "barsPerChord", "repeats", "autoAccompaniment", "feel", "tone", "parts"],
  properties: {
    title: { type: "string" },
    description: { type: "string" },
    bpm: { type: "integer" },
    beats: { type: "integer", enum: [...BEATS_CHOICES] },
    grouping: { anyOf: [{ type: "string", enum: ["auto"] }, { type: "array", items: { type: "number" } }] },
    tempo: { type: "array", items: { type: "object", additionalProperties: false, required: ["bar", "bpm"], properties: { bar: { type: "integer" }, bpm: { type: "number" }, ramp: { type: "number" } } } },
    rit: { type: "object", additionalProperties: false, required: ["bar", "bars", "to"], properties: { bar: { type: "integer" }, bars: { type: "number" }, to: { type: "number" }, q: { type: "number" }, aTempo: { type: "boolean" } } },
    rubato: { type: "number" },
    bossTempo: { anyOf: [{ type: "boolean" }, { type: "object" }] },
    swing16: { type: "number" },
    humanProfile: { type: "string", enum: ["role", "genre"] },
    humanDist: { type: "string", enum: ["triangle"] },
    lockToKick: { type: "boolean" },
    grooveFeel: { type: "string", enum: ["tight", "laidback", "pushed", "genre"] },
    hihatBySection: { type: "boolean" },
    trapRolls: { anyOf: [{ type: "boolean" }, { type: "object" }] },
    chords: { type: "string" },
    barsPerChord: { type: "integer", enum: [1, 2] },
    repeats: { type: "integer" },
    autoAccompaniment: { type: "boolean" },
    feel: { type: "string", enum: [...NEW_SONG_FEELS] },
    ghostDensity: { type: "number" },
    bassApproach: { type: "boolean" },
    bassDensity: { type: "boolean" },
    drumGenre: { type: "string", enum: Object.keys(DRUM_GENRES) },
    tone: { type: "string", enum: ["rock", "metal", "prs"] },
    diGuitar: { type: "string", enum: ["emily", "fsbs"] },
    swing: { type: "number" },
    synth: { type: "boolean" },
    dynamics: { anyOf: [{ type: "boolean" }, { type: "string", enum: ["natural"] }] },
    human: { type: "number" },
    snareTune: { type: "number" },
    autoScoop: { type: "boolean" },
    echoCut: { type: "boolean" },
    mixRules: { type: "number" },
    drumMix: { type: "object" },
    fills: { type: "boolean" },
    sections: { anyOf: [{ type: "string", enum: ["auto"] }, { type: "array", items: { type: "object", additionalProperties: false, required: ["kind", "bars"], properties: { kind: { type: "string", enum: SECTION_KINDS }, bars: { type: "number" }, from: { type: "string", enum: TRANSITIONS }, crash: { anyOf: [{ type: "boolean" }, { type: "number" }] }, add: { type: "array", items: { type: "string" } }, gain: { type: "number" } } } }] },
    scene: { type: "string", enum: SCENE_NAMES },
    layers: { type: "object" },
    occurrence: { type: "boolean" },
    energy: { anyOf: [{ type: "string" }, { type: "array", items: { type: "number" } }] },
    energyOrder: { type: "array", items: { type: "string" } },
    crashAt: { type: "array", items: { type: "string" } },
    modulate: { type: "object", additionalProperties: false, properties: { atBar: { type: "integer" }, at: { type: "string", enum: ["lastChorus", "afterBridge"] }, semitones: { type: "integer" } }, required: ["semitones"] },
    sectionChords: { type: "object", additionalProperties: { type: "string" } },
    loopTail: { type: "string", enum: ["deceptive", "dominant"] },
    form: { anyOf: [{ type: "string" }, { type: "object" }] },
    laps: { anyOf: [{ type: "integer" }, { type: "string", enum: ["auto"] }] },
    lap2: { type: "object" },
    lap3: { type: "object" },
    lap4: { type: "object" },
    loop: { anyOf: [{ type: "boolean" }, { type: "string", enum: ["seamless"] }, { type: "object" }] },
    introType: { type: "string" },
    outroType: { type: "string" },
    bossPhases: { type: "array", items: { type: "object" } },
    motifs: { type: "array", items: { type: "string" } },
    ...AI_SONG_EXTRA_SCHEMA,
    ...AI_SONG_JPOP_SCHEMA,
    parts: {
      type: "array",
      items: {
        type: "object",
        additionalProperties: false,
        required: ["instrument", "role", "volume", "pan", "amp", "notes"],
        properties: {
          instrument: { type: "string", enum: Object.keys(AI_INSTRUMENTS) },
          role: { type: "string" },
          volume: { type: "number" },
          pan: { type: "number" },
          sustain: { type: "number" },
          mono: { type: "boolean" },
          patch: { type: "string", enum: Object.keys(SYNTH_PATCHES) },
          push: { type: "number" },
          barGain: { type: "array", items: { type: "number" } },
          pushMs: { type: "number" },
          human: { type: "number" },
          humanTiming: { type: "number" },
          humanVelocity: { type: "number" },
          humanPitch: { type: "number" },
          swing: { type: "number" },
          swing16: { type: "number" },
          lockToKick: { type: "boolean" },
          reverb: { type: "number" },
          chorus: { type: "number" },
          noRestrike: { type: "boolean" },
          gainDb: { type: "number" },
          fx: { type: "array", items: { type: "object", additionalProperties: false, required: ["type"], properties: Object.fromEntries([["type", { type: "string" }], ...["mix", "ms", "beats", "feedback", "rate", "depth", "freq", "q", "gain", "level", "low", "mid", "midHz", "high", "threshold", "ratio", "bits", "size", "tone", "attack", "release"].map((k) => [k, { type: "number" }]), ["pre", { type: "boolean" }], ["pattern", { type: "string" }], ["kind", { type: "string" }]]) } },
          bright: { type: "number" },
          duck: { type: "number" },
          phrase: { type: "number" },
          sections: { type: "object" },
          modulate: { type: "boolean" },
          motif: { anyOf: [{ type: "object" }, { type: "array", items: { type: "object" } }] },
          keepBreak: { type: "boolean" },
          ampDrive: { type: "number" },
          ampLevel: { type: "number" },
          ampTone: { type: "number" },
          ampCab: { type: "string" },
          ampCabIr: { type: "string" },
          guitarTone: { type: "string" },
          surge: { type: "object" },
          amp: { type: "string", enum: [...NAM_AMP_KEYS, "auto", "direct", "clean", "overdrive", "distortion", "metal", "prs", "jazz", "blues", "funk", "crunch", "hardrock", "punk", "fuzz", "shoegaze", "lofi", "retro8bit", "radio", "loudmetal", "loudrock", "delicate", "crystal", "lead", "modernHigh", "sparkleClean", "jpopClean", "bassSplit", "bassGrind", ...KEYS_AMP_TYPES] },
          ...AI_PART_EXTRA_SCHEMA,
          ...AI_PART_JPOP_SCHEMA,
          notes: { type: "string" },
        },
      },
    },
  },
} as const;

/** AIへの説明（システムプロンプト）。Claude Code から使うときも、この文を読む（`song.mjs guide`）。 */
export const AI_SONG_GUIDE = `あなたは、いろいろなジャンルの曲を作る作曲家であり、編曲家でもあります。依頼に合わせて、次の「AIソング形式」のJSONで1曲を書きます。
ふつうは、人が聴いて楽しむ1曲（歌もの・ボカロ曲・バンド・インストなど）を作ります。ゲームのBGMは、「ゲームの曲」と頼まれたときだけの用途の一つです（下の「ゲームの曲（頼まれたときだけ）」を読む）。頼まれていないのに、ゲームの場面・ステージ・レベルアップのような発想を曲に持ちこまない。

## 大切な決まり
- 完全なオリジナル曲にする。既存の曲（ゲーム・アニメ・映画・J-POP・クラシックの有名曲など）のメロディやコード進行の特徴的な部分を写さない。「〜風」「〜のような」と頼まれたら、ジャンル・雰囲気・楽器の使い方だけを参考にする。
- 1つのパートは同時に1音だけ鳴る（和音はパートを分けて重ねる）。
- 長さは、特に指定がなければ、ふつうの曲は3〜5分（ゲームの曲は60〜90秒のループ）。曲の長さ = コードの数 × barsPerChord × repeats 小節 × beats 拍 ÷ bpm × 60 秒。

## ふつうの曲の作り方（2026-10-25 から既定。ゲームの BGM の作り方を持ちこまない）
- 歌（主旋律）から作る。インストでも、主旋律は「歌う人がいる」つもりで書く。頭の中で歌詞をつけ、言葉のリズム・息つぎ・いちばん言いたい一言（サビ）から旋律を決める。
- 1小節の型をくり返して埋めない。ドラム・ベース・ピアノ・ギターは、フレーズごとに人が弾くように少しずつ変える（同じ型が続くのは BGM の作り方）。
- 伴奏は歌を立てる。歌が動くところは伴奏を控え、歌が休むところで合いの手を入れる。
- 聴く人の心を動かす: 予想させて裏切る（同じ形を2回→3回目で変える）、急な強弱・音の重なりの変化、新しい和音や転調、とても高い音が入る瞬間、強い拍で和音の外の音から解決する動き（倚音）。その直前は次が読めないリズムで期待を作る。
- 遊びを入れる。毎回少しちがう合いの手、くすっとする小さな仕掛け。ただし効果音で場面を知らせるゲームの演出にはしない。
- 音源は曲のジャンルと物語から曲ごとに決める。全曲に同じ要素を足さない。

## ゲームの曲（頼まれたときだけ）
- 「ゲームの曲」と頼まれたときは、"use": "game" を書く。ループ（loop）・継ぎ目の検査・場面プリセット（scene）・ゲームへの登録（--register）は、このときだけ使う。

## 編曲家として（曲の入り方・楽器の重ね方・起伏）
作曲家が旋律と和音を作り、編曲家が「だれが・いつ・どう鳴るか」を決める。旋律を書く前に、先にこの編曲を決める。
- 入り方（イントロ）は曲ごとに変える。毎回「静かな前奏→だんだん楽器が重なる」にしない。次から、曲の場面に合うものを選ぶ。
  1. いきなり全員: 1拍目から全パートとクラッシュ。前奏なし（戦闘・疾走する曲・ボス戦の頭）。
  2. 1つの楽器だけ: ベースだけ・ドラムだけ・ギターのリフだけ・旋律だけで2〜4小節。ほかの楽器は R で休む（ファンク・ロック・町）。
  3. サビ（印象的な旋律）を頭に: 最初の2〜4小節でサビの旋律を聴かせ、そのあとAメロに戻る（ポップス・主題曲）。
  4. 無音と一撃: 1小節の休みのあと、全員が同時に入る。または1拍だけ鳴らして止める（ボス・場面転換）。
  5. ドローン（長い持続音）: パッドや低音の1音を伸ばし、その上に旋律を置く（ダンジョン・民族音楽・神秘的な場面）。
  6. リズムの型だけ: ハイハットやタム、手拍子のような刻みだけで始め、旋律は遅れて入る（ダンス・民族音楽）。
  7. 途中から入る: 旋律を曲の途中の高まりから始め、終わりで頭へつなぐ（くり返しBGM）。
  8. 静かに重ねる: 小さく始めて少しずつ足す。ただし、これは選択肢の1つで、続けて使わない。
- 同じ作り手の曲を並べたとき、最初の10秒だけで区別がつくこと。直前に作った曲と同じ入り方を選ばない。
- 楽器の出し入れ（編曲の表）: セクション（イントロ・Aメロ・Bメロ・サビ・間奏・最後）ごとに、鳴るパートと強さ（1〜10）を表にして決めてから notes を書く。サビで全部、Aメロで半分、間奏で1〜2つにする。2回目は1回目に1つ足す・変える。
- 旋律を弾く楽器は、セクションごとに変えてよい（Aメロは楽器A、サビは楽器Aに楽器Bを重ねる、ソロは別の楽器）。
- 低音・ドラム・和音・旋律の役を分け、同じ音域に楽器を重ねない。音のぶつかりの注意が出たら、どちらかを3度〜1オクターブずらす。
- 足す前に引く。パートを1つずつ消しても曲が成り立つなら、そのパートは要らない。場面の変わり目では2つ以上（楽器を足す・リズムを変える・旋律の高さを変える）変える。同じ進行の2回目は1つ足す・変える（3回くり返したら4回目で変える）。
- つなぎ: 変わり目の最後に、おかず・スネアの連打・全員が1拍止まる空白を置き、次の頭に全員が戻る。ブリッジは2回目のサビの前に置かず、最後のサビの前に置く。
- 動機の育て方: 2〜4音の動機を、逆から・上下を逆に・音を減らして断片に・別の音階に移して、曲全体に使い回す。
- 対旋律: 旋律が長い音のときに短い音で動き、反対向きに動かす。同じ音域でぶつかるなら1オクターブずらす。
- 起伏: 最後のサビの前に、1拍〜1小節、全員を止める（または1つだけ残す）。終わり方も毎回ちがうものにする（ぴたりと止める・余韻を残して消える・最初の入り方に戻る）。

## コード進行は毎回ちがうものにする
- Am F C G のような「いつもの4コード」を使い回さない。書く前に docs/sound/chord-variety-guide.md の進行レシピ（A〜R）から、これまでの曲と違うものを1つ選び、どのレシピかを description に書く。
- 基本の和音（長3・短3）だけにしない。7th・sus・add9・分数コード（G/B）・借用和音（♭VII・iv）・代理コードを1〜2か所入れる。
- 進行の種類を4つ以内にしない。A／Bメロで進行を変える、サビ前で別の進行にする、後半で転調する、終わりのコードを変える、のどれかを入れる。
- 書き出すと、他の曲と進行の形が似ている・基本の和音だけのとき警告が出る。出たら進行を替える。

## 形式
- title / description: 曲名と、どんな曲か（日本語）。
- bpm: テンポ（50〜220）。beats: 1小節の拍（3・4・6・7）。
- chords: コード進行（空白でくぎる。C・Am・F#m7・Bbmaj7・Csus4・Gdim・Eaug・D7 など）。コードごとの長さは「Am*2」（2小節）。セクションごとの進行は sectionChords（sections を配列で書いたとき）、最後のサビの転調は modulate: {atBar, semitones}、ループの継ぎ目は loopTail: "dominant"|"deceptive"。
- barsPerChord: 1コードの小節数（1か2）。repeats: 進行のくり返し回数。
- autoAccompaniment: true なら、コード進行から伴奏（ドラム・ベース・ギター・ピアノ・弦）を自動で足す。自分でドラムやベースを書くときは false にしてよい。feel: 自動の伴奏の雰囲気（rock / pop / ballad / vocaloid＝ボカロ曲のような歌なしのバック（高速・16分の詰まったドラムとピアノ・動くベース・ギターの刻み・左右の弦。bpm 160〜190で）/ dance＝4つ打ち・メロディのように動くベース・ピアノの分散和音・エコーギターの、きれいで現代的な伴奏）。ジャンル別の型（ドラム・ベース・コード楽器がジャンルの型で付く。ベースは 4・8小節目の最後に次の根音へ近づく音を置く）: funk＝16分シンコペ＋ゴースト（bpm 95〜115・swing 0.2・ベース音源 std/slap）／reggae＝ワンドロップ（3拍目にキックとスネア、ベースは1拍目を休む。bpm 65〜90・ベース finger）／bossa＝付点4分＋8分のベース（根音と5度）・弱いクロススティック風（bpm 100〜150・ベース finger）／jazz＝1拍1音のウォーキングベース（根音→3度→5度→次の根音への半音。bpm 120〜220・swing 0.5〜0.7＝速いほど小さく・ベース jazz）／shuffle＝ブルースの8分シャッフル（1-3-5-6-♭7-6-5-3。swing 0.6）／metal＝ツーバス16分とギャロップ・ベースはキックと同じ位置（bpm 140〜200。190を超えると16分を8分に落とす・ベース metal）／disco＝4つ打ち＋オクターブのベース＋裏拍のオープンハイハット／hiphop＝ブーンバップ（キックの位置にベースの長い音。swing 0.3〜0.5）／trap＝808（sub808）がキックの位置から長く鳴る・クラップは3拍目・ハイハットは8分（bpm 130〜160）／dnb＝2ステップ（キック1拍目と3拍目の裏。bpm 165〜180）／halftime＝ダブステップ（スネアは3拍目だけ。bpm 138〜145）。ghostDensity（0〜1）でスネアとベースのゴーストノートの量を決める（human を書くとそれに合わせて増える）。bassApproach: true で rock・pop・ballad にも小節末のアプローチを付ける。bassDensity: true で、sections に合わせてベースの密度を変える（Aメロ＝4分・サビ＝8分の裏がオクターブ・終わり＝根音1音）。drumGenre にジャンル名を書くと、そのジャンルの drumMix・swing・human の推奨値が入る（書いた drumMix はそれが優先）。ブラスト・ギャロップ・トラップのハイハットのロール（x:0.333, ・x:0.125, の拍つき書き）の書き方は docs/sound/drum-genre-guide.md §2.3。
- tone: ギターの音色の方向（rock / metal / prs＝なめらかなリード）。
- synth: true にすると、lead（シンセリード）と pad が電子的なシンセの音色になる。省略（false）だと lead はフルート、pad は合唱に近い生楽器寄りの音色で鳴る（tone が metal / prs の lead はオーバードライブのギター）。ダンス・電子音楽のアルペジオやリードには true にする。
- タム(tom)のパートは、x のかわりに音名で高さを選べる（C4＝高いタム 〜 A2＝低いフロアタム。例 C4:0.25! A3:0.25, G3:0.25 E3:0.25）。フィルを高→低に下ろすときに使う。
- ミキシング（real版＝録音音源で効く）: パートごとに reverb（残響の送り 0〜1。奥に置く脇役は大きく）、chorus（広がりの揺らぎ 0〜1）、bright（-1〜0.5。マイナスで高域を丸く）、duck（0〜0.95。キックに合わせて音量が凹む＝サイドチェイン風。ベースやパッドを、キックの隙間に入れるとき 0.2〜0.4）。ドラムの太鼓ごとのバランスは曲の drumMix: {"hat":{"level":0.7,"pan":-0.35},"snare":{"reverb":0.2},"tom":{"spread":0.7},"crash":{"level":0.85}}（level＝音量の倍率、pan＝左右、reverb＝残響の送り、tom の spread＝高いタムを左・低いフロアを右へ振る広がり、tune＝音の高さを半音単位でずらす -6〜6。タムを低くしたいときは tom の tune を -3 など）。ドラムのパートの pan は効かないので、左右は drumMix で決める。帯域のバランスは、WAVを書き出して tools/audio-check/analyze.py --bands で測れる。
- fills: false にすると、sections の場面の変わり目にドラムのおかずを自動で入れない（省略は入れる）。おかずの型は docs/sound/drum-fills.md。
- autoScoop: false にすると、ギターの長い音（1拍以上）に自動でかかる「半音下から持ち上げて入る」しゃくりを止める。「ギターがキュインキュインする／しゃくりすぎ」と言われたときに使う。メロディの「/」（しゃくり）や「\\」（フォール）の記号も減らし、旋律を高い音域（A5以上）に置かないとなおよい。
- echoCut: true にすると、2026-12-23 より前の鳴り方にもどす。lead・leadGuitar・keys・bell・cowbell・echoGuitar は、弾いた音のあとに自動でエコーを鳴らす（noRestrike: true のパートをのぞく。echoGuitar は noRestrike でも鳴る）。前は、このエコーを止める合図が、弾いた音のほうを止めていて、1.75拍より長い音は、必ずそこで小さなエコーの音だけになっていた（4拍のばしても、1.75拍ぶんしか鳴らない）。短い音も、前の音のエコーが鳴っているうちに同じ高さを弾くと、長さがずれていた。いまは、弾いた音は、エコーなしで書いたときと同じ長さで鳴る（エコーは今までどおり付く）。前に作った曲を、前とまったく同じ音で書き出したいときだけ書く。
- mixRules: 2（**新しく作る曲には、必ず書く**。2026-12-24）。ミキサーの新しい決まりで鳴らす: ① パートの音量（gainDb）が、残響（reverb）・コーラスの送りにも効く。gainDb を下げると、そのパートの残響も同じだけ下がる（前は、残響だけ残って、下げたパートほど奥へ引っこんだ）。パートの奥行きは reverb で決め、大きさは gainDb で決める ② ベース・キーボード・パッドの「重ねの音」（program を書かないときに薄く重なる音色）が、そのパートのエフェクター（fx）と音量を通る。書かない曲は、前の決まりのまま（前に作った曲は、前の決まりで大きさと残響を決めてあるので、書き足さない。書き足すと、残響の量が変わる）。
- snareTune: スネアの音程（半音。-6〜6、0.5刻み。マイナスで低く＝太く落ち着いた音、プラスで高く＝抜けのいい音）。「スネアが高い／低い」と言われたときに使う。録音音源（real版）でだけ効く。
- human: 0〜1。「打ち込みっぽい」と感じるときに足す。各パートのタイミングのずれを大きく、バンド全体を少し走らせたり溜めたり、音の強さ・長さをばらつかせ、長い音（リード・パッド・弦・ブラス）に音量の山をつけ、リード・ギター・弦の音程をごくわずかにずらす。0.3〜0.6が自然、1はかなりラフ。同じ小節のくり返しが多いほど効く（くり返しは、手で書くときに少しずつ変えるのが本筋で、human はその上に重ねる仕上げ）。録音音源（real版）でだけ効く。
- sections: 自動の伴奏（autoAccompaniment: true）に、曲の起伏をつける。"auto" なら定番の構成（導入4 → Aメロ8 → Bメロ4 → サビ8 → 間奏4 → Aメロ → Bメロ → サビ → サビ → 終わり4。曲の小節数に合わせて自動で区切る）。自分で決めるなら [{"kind":"intro","bars":4},{"kind":"verse","bars":8},{"kind":"pre","bars":4},{"kind":"chorus","bars":8}] のように書く（kind は intro・verse・pre・chorus・interlude・bridge・outro と、build（ビルド＝キック・ハイハット・スネア・ベースだけで、スネアを4分→8分→16分と密にして強くする）・break（ブレイク＝鍵盤と弦だけ）・drop（ドロップ＝全部＋頭のクラッシュ。キックとベースが同時に戻る）・solo（ソロ＝リズム隊を小さくして旋律側を立てる）・tag（余韻＝ベース・鍵盤・弦の長音だけ）。bars の合計が曲の小節数になるようにする。ちがうときは最後を延ばすか、後ろを切る）。導入＝ピアノと弦だけ、Aメロ＝ドラム（キックとハイハット）とベースを足す、Bメロ＝スネアとギターを足して少しずつ強く、サビ＝全部とクラッシュ、間奏＝ドラムを抜く、Cメロ・終わり＝静かに。サビの前の小節は、スネアとキックで助走をつける。メロディなど自分で書いたパートには効かないので、メロディ側の強弱は phrase や ! , で付ける。
- 編曲の自動化（2026-10-11。詳しくは docs/sound/arrangement-deep.md 末尾の「実装状況」）:
  - gainDb: 音量の上乗せ（dB。-12〜+18）。volume は内部で音の強さ（ベロシティ）になり約0.22で頭打ちなので、それ以上に大きくしたいパート（リードなど）はこれを足す。+3dB で約1.4倍。
  - guitarTone（ギターの音色プリセット）: パートに "guitarTone": "warm-lead-a"（響く温かいリード。lead アンプの浅い歪み・中域が太い）か "warm-lead-b"（こもった軽い歪みのリード。オーバードライブ＋丸い録音キャビネット）と書くと、アンプ・歪み・高音・キャビネット・残響・ディレイをまとめて入れる（ビブラート・チョーキング・自動のしゃくりなし）。パートに同じ項目を書けばそちらが優先。旋律やソロの leadGuitar・guitar に。
  - fx（エフェクター）: パートに "fx": [{"type":"delay","beats":0.75,"mix":0.2},{"type":"reverb","mix":0.15}] のように、アンプのあとへ書いた順につなぐ（最大8個）。mix＝元の音との混ぜ具合。ms／beats＝delay・pingpong の間隔、feedback＝くり返し、rate／depth＝ゆれ、freq／q＝wah・filter、gain／level＝boost・tubescreamer・fuzz、low／mid／midHz／high＝eq、threshold／ratio／attack／release（秒）＝compressor・pcomp、bits＝bitcrusher、pre:true＝アンプの前につなぐ（歪み・ブースター・コンプ・ワウ・ファズはここが本来の位置）。種類: ${Object.entries(FX_INFO).map(([k, v]) => `${k}＝${v.label}`).join("・")}。ギターのリードに delay＋plate を薄く、ドラムに room、ベースに compressor など。ミキサーの音量・パン・アンプとは別に効く。
  - scene: 場面プリセット。"scene": "battle" のように書くと、sections・feel・tone・dynamics・layers・energy・crashAt・modulate などの既定値が入る（曲に書いた値が優先）。使える場面: ${SCENE_NAMES.join("・")}。bpm が場面の目安から外れると注意が出る。
  - sections の各要素に "from"（この場面に入るときのつなぎ。${TRANSITIONS.join("・")}。stopBeat＝直前の1拍を全員止める、break1bar＝直前の1小節を全員止める、riser＝直前の2小節で強くしてハイハットを16分に、kime＝直前の1小節を全員で同じリズム（1拍目・2拍目のウラ・3拍目）で打つ。break と drop の前は何も書かなくても stopBeat）と "crash"（true／強さ。この場面の頭にクラッシュ）を書ける。例 {"kind":"chorus","bars":8,"from":"stopBeat"}。止めるつなぎは手書きのパートにも効く（持続音を残したいパートは keepBreak: true）。
  - parts[].sections: 手書きのパートをセクションごとに出し入れする。{"intro":0,"verse":0.6,"chorus":1,"solo":{"gain":1,"octave":1}}（数字＝音量の倍率、0＝休み、octave＝オクターブずらし。書かなかったセクションは1）。2本目のギターや対旋律を「サビだけ」「2番から」にするときに、R を並べずに済む。曲に sections（または scene）が必要。
  - layers: セクションの種類ごとに鳴らす群を上書き。{"verse":["kick","bass","keys"],"chorus":{"groups":["kick","hat","snare","bass","keys","guitar","strings","brass"],"from":1,"to":1}}。群は kick・hat・snare・bass・keys・guitar・strings・pad・brass・perc（pad・brass・perc を書いた場面では、pad／choir・brass・tom が strings／snare から独立して出し入れできる）。
  - occurrence: true なら、同じ種類の2回目以降に楽器を1つ足して少し強くする（verse はギター、間奏はハイハットなど）。
  - energy: セクション順の強さ（1〜10。例 [3,4,6,9,5,10]）か曲線の名前（${Object.keys(ENERGY_CURVES).join("・")}）。1〜3＝2群、4〜6＝4群、7〜8＝6群、9〜10＝全群とクラッシュ。群の優先順は energyOrder（省略は kick・bass・hat・keys・snare・guitar・strings。静かな場面は ["keys","strings","bass","guitar","hat","kick","snare"] など）。
  - crashAt: クラッシュを置く種類（省略は chorus と drop）。"last" を足すと最後のサビ／ドロップだけ強く、"afterBridge" でCメロのあとの頭にも置く。
  - modulate: 後半の転調。{"atBar":33,"semitones":1}（小節は1から数える）か {"at":"lastChorus","semitones":2}（at は lastChorus＝最後のサビ／ドロップの頭、afterBridge＝Cメロのあとの頭）。自動の伴奏と手書きパート（ドラム以外）が一緒に上がる。上げたくないパートは modulate: false。
  - 書き出すと、変わり目が弱い・サビがAメロより薄い・最後のサビの前に止める所がない、の注意が小節番号つきで出る。出たら直す。
- dynamics: true にすると、曲の出だし（最初の1/8、最大4小節）を小さく始めて上げ、中盤で一度引いてから戻す（曲の起伏）。同じ音量で続く曲を避けたいときに使う。
- dynamics: "natural" にすると、人が弾いたような強弱を自動でつける（曲全体の山と谷・4小節フレーズごとの息づかい・拍の強弱・音ごとのわずかなばらつき。出だしと終わりは小さく、7割あたりが頂点）。ソロ・バラード・インストで、のっぺりした曲にしたくないときは基本これを使う。ドラムには半分の深さでかかる。
- 勉強した内容のガイド（曲を書く前に、必要なものを読む）:（曲の設計図 <曲>.plan.json の書き方と点検は ai-composition-workflow.md。書き出し後は song.mjs gate・novelty・plan-check） docs/sound/ai-composition-workflow.md（AIで作曲する手順・点検）／chord-theory-deep.md（ジャンル別・場面別の進行。分数コード G/B、6・9・add9・m7b5・7sus4・maj9 も書ける）／bassline-guide.md（ジャンル別のベース）／drum-genre-guide.md（ジャンル別のドラムと drumMix）／sound-design-basics.md（音づくり・帯域）／mix-patterns.md（ミックスのパターン56個と症状別の直し方）／arrangement-deep.md（編曲）／mastering-guide.md（仕上げ）／amp-sim-guide.md（アンプ）。
- 楽器ごとの点検: 「node tools/composer/song.mjs inspect <曲.json> [--aes] [--bass ... --guitar ...]」で、楽器の種類ごとに音を分けて、大きさ・帯域・重心・出だしの硬さ・プチッ（どの楽器から出ているか）・楽器どうしのぶつかり（・--aes で楽器ごとの点数）を表にする。点数が上がらない・ぐじゃぐじゃする・雑音が出るときに、どの楽器が原因かを探す。
- 書き出しの仕上げ（コマンドの引数。曲のJSONには書かない）: --master-preset game（-14LUFS）・rock（-10）・loud（-8）・calm（-16）、--space hall|room|plate（自作IRの畳み込み残響）、--space-wet、--widen。natural の曲は圧縮をやさしくして強弱の起伏を残す。
- vocals: 歌（2026-10-18 追加。書き出し（--wav）のときに歌声エンジン tools/singer/sing.py が歌わせ、伴奏に混ぜる。作曲ソフトの画面では鳴らない）。[{"voice":"teto","notes":"R:1 E4:0.5:き G4:0.5:り A4:1:の ..."}] のように書く。notes は「音名:拍:歌詞（ひらがな1音。きゃ・しゅ のような小さい字つきも1音）」、休みは R:拍、「音名:拍:ー」は前の母音のまま音程だけ変える。音名のあとの ! で強く、? で弱く。voice は teto（通常）・teto-soft（弱音源。やわらかい）。声の調整: blend {"voice":"teto-soft","amount":0.5}（2つの声の形を混ぜる。透き通った声）・formant（1.0〜1.08。上げると明るく軽い）・breathy（0〜0.5。息まじり）・air（高い音の空気感 dB）・consonant（子音の強さ。1.3 前後）・vibrato（長い音のビブラートの深さ、セント。既定 16）・reverb・pan・volume・transpose。曲全体の vocalLevel で歌の大きさ（1=伴奏より +2dB）。ボーカルチョップの加工（2026-12-03）: chopFx {"pitch":半音（高く短く・声の形ごと上がる）,"gate":音の長さの何割を残すか,"stutter":何拍ごとに頭をくり返すか,"reverse":true,"crush":0〜1}（音ごとに切って加工。tools/singer/sing.py の chop_fx）。歌詞の音が音源にあるかは python3 tools/singer/sing.py check <曲.json>、歌詞が聞き取れるかは python3 tools/singer/hear.py <歌.wav> <歌詞> で調べる。歌の楽譜（UST）も一緒に書き出す（UTAU・OpenUtau・Synthesizer V で開ける）。音源は配布禁止なのでリポジトリに入れない（docs/assets-credits.md）。歌の音域は B3〜E5 が楽に出る（F#5 まで）。歌の旋律は1音1拍より細かい 8分を基本に、行の終わりを長くのばす。
- parts: 自分で書くパート。1曲に1〜32パート（MIDIのチャンネルは16なので、同じ楽器は同じチャンネルにまとまる）。**ドラム以外のチャンネルは15まで**: 楽器（patch）・pan・reverb・chorus・bright・duck・detune・attack・release のどれかが違うパートは別のチャンネルになり、15を超えると後ろのパートが別の楽器の音で鳴る（書き出しで「MIDI のチャンネルが足りません」と出る）。同じ楽器の和音のパート（ピアノの右手3音など）は、これらの値をそろえて1つのチャンネルを共有させる。fx・gainDb もチャンネルごとなので、共有するパートは同じにする。
  - instrument: 楽器（下の一覧）。role: 「メロディ」「ハモリ」「ベースライン」など。
  - sustain: 音の伸び（0.2〜3、省略は1）。0.3〜0.6＝スタッカート（歯切れよく。ピアノ・ギターの刻み・シンセの刻み）、1＝ふつう、1.5〜3＝余韻を残す（ハープ・鐘・パッド・琴・アルペジオ）。長くした音は次の音に重なる。
  - phrase: フレーズの長さ（拍。2〜32。メロディは4か8がおすすめ）。その長さごとに、出だしを少し弱く→山で強く→終わりを引く強弱がつく（機械的に平らな演奏をさけ、歌うような表情になる）。ドラムでは使わない。
  - volume: 0.1〜0.35 くらい（メロディ 0.22〜0.3、伴奏 0.1〜0.2）。pan: -1〜1。amp: ギター・ベースのアンプ（auto / clean / overdrive / distortion / metal / prs、ジャンル別: jazz / blues / funk / crunch / hardrock / punk / fuzz / shoegaze / lofi / retro8bit / radio / loudmetal＝ラウドメタル / loudrock＝ラウドロック / delicate＝繊細な弱い音 / crystal＝透き通るクリーン。2〜4kHzの刺さりを抑えた、耳にやさしい明るさ / lead＝浅い歪み＋中域の厚みで歌うリード / modernHigh＝現代的な高ゲイン（締まった低音・ゲート付き・刻み向き） / sparkleClean＝歪みなしのきらびやかなクリーン。高域は耳にやさしく丸める / jpopClean＝J-POPのクリーン。歪みなし・低域100Hz以下を切り、2kHzに輪郭、8〜9kHzから落とし、粒をそろえる圧縮つき。刻み・アルペジオ向き）。ほかの楽器は auto。
  - notes: 「音名:拍」を空白でくぎる。例 "E5:1 D5:0.5 R:0.5 C5:2"。R は休み。音名は C4（ド）〜B4 のように、シャープは #、フラットは b（例 F#4, Bb3）。拍のあとに奏法の記号を付けられる: ! アクセント（強く）・,（弱く）・\'（スタッカート）・_（レガート。次の音につなげる）・~（ビブラート）・^（ベンドアップ）・/（しゃくり）・\\（フォール。詳しくは下の「奏法の書き方」）。例 "E5:1! D5:0.5\' C5:2_ A4:2^^~"。拍は 0.25（16分音符）・0.5・0.75・1・1.5・2・3・4 など。
  - ドラムのパートは、音名のかわりに x（打つ）、X（強く）、o（弱く＝ゴーストノート）、O（オープンハイハット。ハイハットだけ）、R（休み）。1文字＝16分音符のグリッド記法も使える: "g:x...x...x...x..."（x 打つ・X 強く・o 弱く・. 休み）。例 kick "x:1 R:1 x:0.5 x:0.5 R:1"。
  - notes の合計の拍が曲の長さより短いときは、くり返して埋める（ドラムの1〜2小節の型やリフを短く書ける）。メロディは曲全体ぶん書くのがよい（Aメロ・Bメロ・サビのように変化をつける）。

## 楽器
${Object.entries(AI_INSTRUMENTS).map(([k, v]) => `- ${k}: ${v}`).join("\n")}

## よい曲にするコツ
- メロディは、コードの音（根音・3度・5度）を拍の頭に置き、間を音階の音でつなぐ。跳躍のあとは反対向きに戻る。
- 動機（2〜4音の短い形）をくり返し、少しずつ変える。サビは音域を上げ、長い音を使う。
- ベースは根音を中心に、コードの変わり目の前に経過音を入れる。ドラムは、キック・スネア・ハイハットの基本の型に、4小節や8小節ごとのフィル（タムやスネアの連打）とクラッシュを入れる。
- 曲の物語と気持ちに合った速さと調（明るい=長調、暗い=短調。切なさは長調の中の短調の和音や倚音）を選ぶ（ゲームの曲なら、場面に合わせる）。
- きれいで現代的な音にするには（フリーBGM 1000曲を測って分かったこと）: キック・ベース・メロディは真ん中（pan 0前後）、和音の楽器・弦・パッド・ギターは左右に大きく振る（-0.9〜0.9）。歪んだギターは音量を小さめ（0.05〜0.1）にし、低音と響きの楽器（弦・パッド・合唱）で厚みを出す。
- ラウドメタル・ラウドロックにするには: tone を "metal"（ロックなら "rock"）にし、リズムギターは amp を loudmetal（ロックは loudrock）にして左右に振る（-0.9 と 0.9 の2本を同じ刻みで）。キックは速い連打（0.25拍）、ベースは amp を auto にして根音を刻みギターに合わせる。歪みギターの volume は 0.05〜0.12 まで（大きくすると音割れの元）。壁のような厚みは、ギターを重ねるより弦・合唱・ブラスの低い響きで足す。サビ前はドラムとギターを一度止め（R）、サビで全部を戻す。
- ジャンル別の作り方（詳しくは docs/sound/genre-guides.md、編曲は docs/sound/arrangement-guide.md）:
  - メタル: 短調（E・D・Aマイナー）、bpm 140〜200。リフは根音の16分刻み（0.25 0.25 0.5 のくり返し、記号 ' で短く ! で拍頭を強く）。進行は i ♭VI ♭III ♭VII（Em C G D）、終わりを V で閉じる。ドラムはツーバス（kick 16分）・スネア2、4拍・4〜8小節ごとのフィル。ベースはギターの根音に合わせ、sub808 の低音で重さを足す。出だしは曲ごとに選ぶ（いきなり全員・リフだけ・キックだけなど）。ブリッジで一度止める。
  - ロック: I・IV・V が中心（C G Am F、Am F C G、I IV V I）。根音（と5度）を8分で刻み、サビで大きく。ベースはルート弾き、ときどき5度・オクターブ。ドラムは8ビート。構成は Aメロ・Bメロ・サビ・ギターソロ・サビ。
  - ジャズ: bpm 120〜200、swing 0.5〜0.7。ii-V-I（Dm7 G7 Cmaj7）と 7th・9th・13th。ベースは1拍1音のウォーキング（根音→経過音→5度→次の根音へ半音で近づく）。ドラムはライド風のハイハット、キックはごく弱く、スネアはゴーストノート。構成はテーマ・アドリブ・テーマ。
  - J-POP: bpm 90〜180。王道進行 IV V iii vi（F G Em Am）、IV I V vi、vi IV V I。V の前に副ドミナント（E7 など）で緊張感。Aメロは低く語り、Bメロでせり上げ、サビで音域を一気に上げる。サビ前にブレイク。16ビートの軽いドラム、指弾きのベース。
  - ゲームの曲（頼まれたときだけ）の場面: 町＝bpm 80〜110・長調・ハープ/フルート/ギターでドラムなし。フィールド＝bpm 100〜130・大きな跳躍と長い音。ダンジョン＝bpm 60〜90・短調・余韻の長いパッドと単音（ドラムなしも可）。戦闘＝bpm 150〜190・短調・刻みとキック・入りは短く。ボス＝戦闘より重く、合唱・ブラスの壁、通常戦闘の動機を引用。悲しい場面＝bpm 55〜80・ピアノと弦の長い音・休符を多く。ゲームの曲は繰り返し流れるので、終わりを V か IV にして頭の I につなげ、くり返しのたびに1か所変える。
  - オーケストラ・映画: 弦（土台と旋律）・木管（色づけ）・金管（力強さ）・打楽器（山場）。旋律はオクターブで重ねると太くなる。小さく（弦だけ）→木管→金管と打楽器で山場。全員を鳴らし続けず、休む楽器を作る。
  - ローファイ: bpm 70〜85、エレピ・ピアノ、7th・9th を足した I-vi-ii-V や ii-V-I を1コード2小節でゆったり。ドラムは間を残し swing 0.2〜0.4。
  - ボサノバ: bpm 110〜140、クリーンギターで根音と5度を交互に低音、指が和音。7th・9th。ファンク: bpm 95〜115、slap ベースの16分シンコペ、ギターの短いカッティング、1〜2コードを長く。レゲエ: bpm 70〜90、3拍目だけキックとスネア、ギターは裏拍だけを短く。
  - 和風: 都節（C Db F G Ab）＝哀愁、律（C D E G A）＝明るい、琉球（C E F G B）。コードは少なく sus4 とドローン。和太鼓の二層（地打ち＝キックとベース、表打ち＝tom とスネア）。koto・shamisen・shakuhachi。
  - プログレ・変拍子: beats 3・6・7（7拍子は 2+2+3 か 3+2+2 で数える）。ポリリズムは3対2（メロディ3拍の動機、ドラム4拍の型）。動機を変奏し、半音上・短3度上の転調で山場を作る。
  - 技術の深掘り（詳しくは docs/sound/craft-guides.md）:
    - メロディ: 輪郭はアーチ型で、最高音は1フレーズに1回・中盤より後ろ。順次進行が主役、跳躍のあとは逆向きに戻る。2〜4音の動機を、高さをずらす・リズムを変える・後半を切る、で育てる。4小節を「問い（不安定な音で終わる）」と「答え（根音か3度で終わる）」にする。サビは Aメロより2〜4度高く、サビ前に1拍の休符。
    - 旋律の設計図（docs/sound/melody-craft-guide.md §2。場面ごとの型は §4 の型1〜38）: ①場面・テンポ・音域（9度以内）を決める ②リズム型を2〜3種に絞る（リズムだけ叩いて面白いか） ③動機3〜7音（跳躍は1回まで） ④2小節の単位にならべる（問い→答え） ⑤頂点は1フレーズに1回、後ろ3分の1の強拍 ⑥小節の頭と長い音は和音の構成音 ⑦2回目は1〜2音だけ変え、3回くり返したら4回目は別の形 ⑧問いは主音以外、答えは主音で終わる ⑨4小節に1回は休符か2拍以上の音（息） ⑩単調と言われたら、音より先にリズムを変える。書いたら score-check.mjs の旋律の点検（頂点・同音・リズム型・息）を通す。
    - 和声: 次のコードの5度上を直前に置く副ドミナント（C→Am の前に E7）。借用和音は iv＝切なさ、♭VI・♭VII＝力強さ。短調の最後を長調の I で終えるピカルディ終止。ベースをなめらかに下げる（C G/B Am C/G F）。転調は曲の後ろの1/4で、最後のサビの頭に半音か全音上げる。
    - ベース: キックの位置に噛み合わせ、キックのない位置は経過音か5度。コードの変わり目の前に、次の根音の半音下・半音上・5度。メロディが動くところでは動きを抑える。
    - ドラム: フィルは1〜2小節でセクションの最後。スネア16分→タム（高→低）→次の小節頭に crash。フィルの中で少しずつ強く（X と o）。ハーフタイム（スネアを3拍目だけ）は重く聞こえる。
    - アレンジ: 先にセクションごとの強さを1〜10で決める（導入2→Aメロ4→Bメロ6→サビ9→ブリッジ3→最後のサビ10）。Aメロ→Bメロで楽器を1つ、Bメロ→サビで2つ足す。2番は1番に1つ足す。頂点の直前に1拍〜1小節、全部を止める。低音は真ん中、和音の楽器は左右。
    - 旋法（主音 C の場合）: ドリアン＝洗練された短調（6度が自然）、フリジアン＝暗い・エキゾチック（2度が半音下）、リディアン＝浮遊感（4度が半音上）、ミクソリディアン＝ブルージーな長調（7度が半音下）、エオリアン＝悲しい、ロクリアンは短く挟むだけ。特徴の音を長い音やアクセントに置く。
    - 楽器: 弦＝長い音と低弦の土台、木管＝合いの手、金管＝山場だけ（出番を絞る）、ギターの刻みは低い開放弦（E2・A2・D3）、ピアノは左手が低音・右手が和音。同じ帯域に楽器を重ねるとにごる（キック60〜145Hz・ベース80〜200Hz・ギター150〜300Hz・300〜500Hz は厚く重ねない）。
    - リズムの型: ギャロップ＝0.5・0.25・0.25 のくり返し、ブラスト＝kick と snare を16分で交互に、ハーフタイム＝スネアを3拍目だけ、シャッフル＝swing 0.6〜0.7、6/8＝beats 6で1拍目と4拍目が強い。
    - 対旋律: メロディの休符のところに4〜5音の答えを置く。メロディが上がるとき下げる（反行）。低いほうが安全。常に鳴らし続けない。
    - 奏法の書き方（詳しくは docs/sound/craft-guides.md の13）: 音の長さのあとに記号を付けて重ねる。~ ビブラート（~~ で深く）、^ ベンドアップ（1つ＝半音、2つ＝全音）、/ しゃくり（下から入る）、\\ フォール（終わりで落とす）。例 A4:2!^^~。長い音（1拍以上）のギター・リード・弦・ブラス・ボーカル系に使い、毎音には付けない（山場の1〜2音だけ）。パームミュート＝' で短く、拍頭だけ !。ハンマリング・プルオフ・スライド＝短い音（0.125〜0.25）を _ でつなぐ。ストローク＝和音を複数パートに分け、パートごとに push を 0.01〜0.03 ずらす。ゴーストノート＝弱く短い音（, と '）を休符の位置に混ぜる。
    - ドラムの強弱: ゴースト（o）＜ふつう（x）＜アクセント（X）。サビほど強く（Aメロ＜Bメロ＜サビ）。スネアは push +0.02〜0.04（あと乗り）、ハイハットは -0.01〜-0.02（前のめり）、キックとベースは 0。フィルは少しずつ強くして（g:xxxxXXXX）1〜2拍で必ずノリに戻る。ハイハットは小節ごとに強弱の型を変える。
    - 弦: 背景は sustain 1.5 の長い音、旋律はレガート（_）、アクションはスタッカート（'）の速い連打、トレモロは同じ音を 0.125〜0.25 拍でくり返す。ピアノ: 左手は根音と5度、右手は和音で、旋律を ! で強く伴奏を , で弱く。ブラス: 長い音の頭を ! で、山場は ' の連打。合唱・木管は phrase で山なりの強弱、息継ぎの休符。
    - 仕上げの確認: 最初の4小節で雰囲気が伝わるか、サビの最高音が Aメロより高いか、2回目の同じ進行で1つ変えたか、切り替わりにフィル・休符・crash があるか。
  - ボカロ風のバック（歌なし）: bpm 160〜200、feel は vocaloid（autoAccompaniment を true にすると、16分のハイハット・シンコペのキック・動くベース・16分のピアノ・8分のギター・左右の弦が付く）。歌のパートはシンセのリード（lead、synth: true）に任せ、声（choir）は使わない。メロディは音域を広く、8分・16分の早口のフレーズ、サビで高く、ブレスの休符を入れる。コードは1小節1コードで、短調なら Dm Bb F C のような進行。最後のサビの前に半音上げる。自動の伴奏は最初から最後まで同じなので、起伏が欲しいときは、導入（ピアノと弦だけ）→Aメロ（リズムを足す）→Bメロ（ギター）→サビ（全部）→間奏（リズムを抜く）と、パートをセクションごとに自分で書く（見本: assets-src/ai-songs/vocaloid-style-demo.json）。
  - ギターの音色（patch）: leadGuitar は標準だと歪んだ音色。クリーンなソロ・単音のメロディにしたいときは patch に cleanGuitar（クリーン）・jazzGuitar（丸い）・nylonGuitar（ナイロン弦のアコースティック）を指定し、amp は clean にする。steelGuitar・mutedGuitar はゲーム用の録音音源に入っておらず、ピアノの音になるので使わない。
  - シンセの音色（パートの patch）: 指定すると楽器のかわりにシンセ音で鳴る（ドラム以外）。波形の性格: squareLead＝丸く芯のある角ばった音（旋律・8bit寄り）、sawLead＝明るくぎらつく音（旋律・サビ）、supersawPad＝現代的な厚いスーパーソーの和音（0.3秒でふくらむ。メタルコア・EDM のサビの壁。duck 0.3 前後＋chorus＋残響で空間）、glassPluck＝ガラスのようなきらめきのプラック（2秒の長い尾。ピンポンディレイと残響で空間に散るアルペジオ）、calliope/chiff＝息づかいのある柔らかいリード、charang＝歪んだ攻めのリード、fifths＝5度が重なる力強いリード、bassLead＝低音と旋律を兼ねる。パッド: warmPad（やわらかく広がる）、newAge＝きらめく、halo＝聖なる、sweep＝うねって広がる、metalPad＝冷たく金属的、bowedGlass＝ガラスのような弦。ベース: fretlessBass＝なめらかに歌うフレットレス（ベースで旋律を弾くとき）、acousticBass＝ウッド寄り、slapBass＝はじけるスラップ、synthBass1＝太く丸い、synthBass2＝硬く尖った、ギターの飾り（2026-10-22。EG-IPT の DI 録音で、パートの amp で歪ませて使う。コーラスは掛けない）: guitarFx＝鍵盤で種類を選ぶ（C2・C#2＝ピックスクレイプ長い、D2・D#2＝ピックスクレイプ短い、E2＝指で弦をこする長い、F2＝同じく短い、F#2・G2＝弦を手でたたく「ジャッ」、G#2＝ボディをたたく、E3〜E6＝本物のナチュラルハーモニクス〔鳴る高さの音名で書く〕）、guitarSlideUp／guitarSlideDown＝書いた音を弾いて約0.4秒後に全音上／下へすべる（A#3〜A5）。本物のシンバルの効果音（2026-10-22。合成音ではない）: cymbalFx＝音名で種類を選ぶ。C＝逆再生クラッシュ・D＝逆再生チャイナ・E＝スウェル（マレットのロールのクレッシェンド）は、**音符の長さぶん盛り上がって、音符の終わり（次の拍の頭）に山が来る**（例 サビの頭の手前2拍に "R:6 C4:2"。山の所に crash を重ねる。長さは 0.25〜4秒〔スウェルは 8秒〕の録音から近いものが選ばれる）。F＝クラッシュの長い一打・F#＝クラッシュ2・G＝チャイナ・G#＝チャイナ2・A＝サスペンデッドシンバルのふちの強打・B＝ロールのディミヌエンド（約21秒。曲の終わりに）。一打は長めの音符で書く（余韻を切らない）。オクターブはどれでもよい。bassMute＝指で止めた短い音（書き出しの --bass bnb／bnb-loud のときだけ本物の録音。volume 0.18〜0.22 なら、ふつうの音＝スタッカート、「,」＝ゴーストノート（強）、「,,」＝ゴーストノート（弱）。ふつうのベースと別のパートにして、ゴーストやキメの短い音だけを書く）。刻み: polysynth＝和音の刻み、synthStrings1/2＝厚い弦。飾り: crystal・iceRain・brightness・starTheme＝きらきらした余韻（ここぞの場面だけ）、atmosphere＝暗い空気、goblin・echoDrops・soundtrack＝不思議・映画的。ジャンル別の追加音源（2026-10-20。録音・合成の音源で鳴る）: ジャズ＝altoSax（アルトサックス）・bariSax（バリトンサックス）・mutedTrumpet（ハーマンミュートのトランペット）、ウッドベースは書き出しの --bass rubner（1958年のコントラバスの指弾き）。ケルト＝folkHarp（フォークハープ）・tinWhistle（高い縦笛。ティンホイッスルの代わり。C5〜C7）・frameDrum（枠太鼓＝バウロンの代わり。C3＝大きい太鼓・C#3＝大きい太鼓のミュート・D3＝手のひら・E3〜F#3＝小さい太鼓の同じ順。音程は変わらない）。instrument bagpipe は本物の録音（ドローンは G2・G3）。現代的なシンセ（2026-10-25。自作の合成・ステレオ）＝modernLead（歌の役のリード）・brightLead（明るく太いリード）・modernSupersaw（サビの和音の壁）・fbChord（フューチャーベースの和音。duck でうねり）・modernPad・modernPluck・kawaiiArp・popBell・vocalChop（ボーカルチョップ風。声ではない）・modernBass。プロ用のシンセ Surge XT のプリセットを録ったリード（2026-10-25。人間が聴いて選んだ）＝surgeTropics（明るく抜ける。減っていく音）・surgeHappySaws（あたたかいソーの重ね）・surgeFormantPulse（声のような丸いパルス）・surgeDnaSeq（はずむポップ感）・surgeParaphonic（フォンク向け）・surgeResofest（宇宙の曲向け）。Surge XT のパッド＝surgePadHineVertigo（うねって流れる）・surgePadNeverending（終わらない広がり）・surgePadSparkly（きらきら）・surgePadVerbPad（響きの多い）・surgePadCrystals（結晶のような）・surgePadNewtonWasEvil（暗く重い）・surgePadStringPad（弦のような）・surgePadMwPulsating（脈打つ）・surgePadBellPad（ベルの混ざった）・surgePadBright（明るい）・surgePadFifths6（5度の重なり）・surgePadClassicStrings（昔ながらのシンセの弦）・surgePadBowed（弓でこすったような）・surgePadPad2Mw（やわらかい）。Surge XT の鍵盤＝surgeKeysDxEp（FM のエレピ）・surgeKeysDxTonez（FM の明るい鍵盤）・surgeKeysNanowave2Oscs（なめらかな電子鍵盤）・surgeKeysBellKeys3135（ベルの鍵盤（1つの鍵で 1・3・5度の和音が鳴る））・surgeKeysElectricNightmares（少し不気味な電子鍵盤）・surgeKeysGluckophone（鉄琴のような）・surgeKeysFmPiano1（FM のピアノ）・surgeKeysNanowaveWithNimbus（粒の広がる電子鍵盤）・surgeKeysBellPiano（ベルの混ざったピアノ）・surgeKeysAliasGlassPiano2（ガラスのピアノ）・surgeKeysFmEPiano135（FM エレピ（1つの鍵で 1・3・5度の和音が鳴る））・surgeKeysDizzy（ゆれる鍵盤）・surgeKeysBellKeys2156（ベルの鍵盤（1つの鍵で 1・5・6度が鳴る））・surgeKeysLightEp（軽いエレピ）。Surge XT の和音の刻み＝surgeChordPluckCharacter（はじく和音）・surgeChordInsideThePlace（こもった空間の和音）・surgeChordXyloChill（木琴のようなゆるい和音）・surgeChordMinorSynthPiano（シンセのピアノ）・surgeChord5thElement（5度の力強い和音）・surgeChordVisitorPlayground（不思議な遊び場）・surgeChordBellSquare2（ベルと矩形波）・surgeChordReset（すっきりした刻み）・surgeChordFreeform（自由に動く）・surgeChordHappyOldVibe（明るく懐かしい）・surgeChordQuasi（少しゆがんだ）・surgeChordCall（呼びかけるような）・surgeChordUnisonMinority（厚いユニゾン）・surgeChordMg（太いアナログ風）・surgeChordEldorado（きらびやかな）。Surge XT のベース（パートの instrument は bass のまま patch で選ぶ）＝surgeBassPasty（ねばりのある太い（メイン））・surgeBassAnalogBassImaged（アナログ風の広がるベース（メイン））・surgeBassCatBass（うなる）・surgeBassWarmSquare（あたたかい矩形波）・surgeBassEmulation（本物のシンセベースのような）・surgeBassPop（はずむポップなベース）・surgeBassModernDirtyFat（現代的に汚れて太い）。Surge XT のプラック＝surgePopcorn（ポップコーンのようにはじける）・surgeBell1（澄んだベル）・surgeGuzheng（箏（こと）のような弦）・surgeRetroWave（80年代風のきらめき）・surgeConvex（丸く太い）・surgeWoody（木をたたいたような）・surgeFantasyBell（幻想的なベル）・surgeNicePluck（素直で明るい）・surgeWaveguide（弦をはじいたような）・surgeFriendly（やさしい）・surgeMixedFeelings（少し切ない）。プロの弦の奏法（2026-11-07。VSCO 2 CE の録音）＝stringsSpiccato（弦の合奏の短くはずむ刻み。8分・16分のオスティナートに。instrument は strings）・stringsTremolo（弦の合奏の細かいふるえ。盛り上がりの長い音に）。これは「使える音の候補」（人間が聴いて使えると選んだもの）で、使う決まりではない。曲のジャンルと物語に合うときだけ選ぶ。季節の音と小さな打楽器＝seasonFx（音程は変わらず、鍵盤で種類を選ぶ: C4 蝉・C#4 夕方の蝉・D4 鈴虫・D#4 コオロギ・E4 雨・F4 風鈴・F#4 小鳥・G4 波・G#4 雪の鈴・A4 秋風と落ち葉・A#4 春のそよ風・B4 手拍子・C5 カウベル・C#5 指パッチン・D5 花火。長い音符で書く）。電子音楽・テクノポップ・ダンス・ボカロ＝pluckSynth（ポンと減衰するプラック。sustain 0.4〜0.8）・chipPulse25／chipPulse12（ファミコン風のパルス波 25%／12.5%）・reeseBass（うなる太いベース）・fxRiser（効果音。C4＝4秒のライザー・D4＝8秒のライザー・E4＝ダウンリフター・F4＝逆再生シンバル（合成。2.2秒。本物の録音の cymbalFx の C を使う方がよい）・G4＝サブドロップ（ドーン）・A4＝ホワイトノイズのシュッ）。ドラムは書き出しの --drums electro（アナログのドラムマシン風。キックは締まったダンスのキックに、別のアナログ風キックが薄く重なる。808 の長い低音は sub808 をキックの位置に）。使い分けの定石: パッドは sustain 2〜3 で長い音、ピッチは低めに；プラック（ぽん、と減衰する音）は polysynth か crystal に sustain 0.4；リードは ~（ビブラート）と phrase で歌わせる；ベースは根音を低く、旋律と音域を重ねない。声に聞こえる音は入れていない。
  - ブルース: 12小節（I I I I / IV IV I I / V IV I V）・7th・swing 0.5・ブルーノート。ワルツ: beats 3・1拍目が強い。チップチューン: 少ない音色・速いアルペジオ・短いフレーズのくり返し。
  - 音程つきのタム（rotoTom＝ロートタム・cannonTom＝キャノンタム・inchTom＝インチ違いのタム。instrument にも patch にも同じ名前を書く）: 鍵盤の音名がそのまま太鼓の基本の高さ。インチ ↔ 音名の目安は 18"＝F2・16"＝A2・14"＝C3・13"＝C#3・12"＝D#3・10"＝F3・8"＝A3・6"＝B3（高さは 1500÷インチ Hz）。フィルは大きいほうから小さいほうへ（F2→A2→C3→D#3→F3→A3）下ろす。ふつうの tom（kick／snare と同じドラムのパート）とは別に、パートを1つ使う。書き出しでは自動でオーケストラ音源が選ばれる。
  - オーケストラの楽器: パートの patch に violin・viola・cello・contrabass・pizzicato・stringEnsemble・slowStrings・trumpet・trombone・tuba・horn・brassSection・oboe・bassoon・clarinet・piccolo・flute・timpani・glockenspiel・marimba・churchOrgan・reedOrgan を選ぶと、録音のオーケストラ音源（VSCO 2 CE）で鳴る（書き出しでは自動で選ばれる）。instrument は音域の点検用に strings（弦）・brass（金管）・panflute（笛）などを合わせる。弦と木管は伸ばす音が得意（ループ再生）、ハープ・ピチカート・ティンパニ・マリンバは減衰する短い音。独奏は「1パート1旋律」、重ねたいときは stringEnsemble や instrument: strings（合奏）を足す。ピアノは書き出しの --piano salamander でグランドピアノの録音になる。
  - ベース・ドラムの音源は、書き出しの --bass と --drums に rock / metal / jazz / jpop を選べる（ジャンルに合わせる）。
- 使わない音は docs/sound/banned-sounds.md を見る（人間がダメと決めたギターの作り方がある）。
- 民族音楽にするには: 国・地域の「音階」で notes を書く（例: 琉球風＝C・E・F・G・B、日本の都節（陰旋法）＝C・Db・F・G・Ab（なお C・D・Eb・G・Ab は平調子で別の音階）、インド風（バイラヴ）＝C・Db・E・F・G・Ab・B で、ドローンの低い持続音を1パート足す、中東風（ヒジャーズ）＝C・Db・E・F・G・Ab・Bb で Db–E の増2度、アイルランド風＝Dドリアン、ケルト・北欧風＝ペンタトニック）。和音は少なく、ドローン（根音と5度の長い音）にすると雰囲気が出る。楽器は sitar・koto・shamisen・kalimba・panflute・shakuhachi・ocarina・fiddle・bagpipe・harp・banjo。打楽器は tom と hihat を、小さな音量で不規則なリズムに。**実在する民謡・曲のメロディは使わない**（CLAUDE.md 1-1）。
- ダンスミュージックにするには: bpm 120〜132、feel は dance（自動伴奏で4つ打ちキック・オフビートのハイハット・動くベースが付く）。自分で書くなら、kick は毎拍 "x:1"、hihat は裏拍 "R:0.5 x:0.5"、snare（クラップ）は2・4拍、ベースは sub808 か bass で8分音符の刻み（根音とオクターブ）、リードは lead、アルペジオは keys や bell。8小節ごとに、ドラムを抜く「ブレイク」を作り、直前に snare の16分の連打（0.25拍）でせり上げ、次の小節でキックを全部戻す。音量は kick 0.2・ベース 0.17・リード 0.1 前後。
- ヒップホップにするには: bpm 78〜95（ハーフタイムなら140〜160）、kick は1拍目と「3拍目の手前（2.5拍）」などで間を作り、snare は2・4拍、hihat は8分か16分で、ところどころ 0.25 拍の連打（トラップ風）。ベースは sub808 の長い音（C1〜C2）を、キックに合わせて置く。メロディは keys・piano・bell・pad の短い反復（2小節のループ）で、コードは 7th を使うと雰囲気が出る。サンプリングは使わず、音は自分で書く。
- ジャンルは自由に選んでよい（レトロな音に限らない）: ジャズ（swing・7thコード・ウォーキングベース・amp: jazz）、オーケストラ（strings・brass・harp・choir・tom、amp は auto）、アンビエント（pad・choir・bell・wind を長い音で。ドラムなし）、フォーク・カントリー（guitar・banjo・fiddle）、ボサノバ（guitar・ゆるいハイハット）、R&B・ソウル（keys・slap・amp: funk）、EDM・ハウス・トランス（上のダンス）、ロック・パンク・メタル（amp: hardrock / punk / loudmetal / loudrock）。曲の場面と合うジャンルを先に決めてから、テンポ・音階・楽器・アンプをそろえる。
- 旋律の育て方: 4小節のまとまりで、1小節目の形（リズムと音の上下）を、2小節目で音階の2〜3度ずらして繰り返す（反復進行）と、旋律が育つ。3〜4小節目で変化をつけ、4小節目の終わりは安定した音（主音やコードの根音・3度）に落ち着かせる。大きく（5度以上）跳んだら、次は逆向きに順次進行で戻る。サビは Aメロより音域を高く、音数と強弱を増やす。
- 対旋律とハモリ: メロディが長い音のときに、別のパートが動く（逆に、メロディが動いているときは伴奏は動きを抑える）。ハモリはメロディの3度か6度下に付け、メロディと同じ音域・同じ楽器に重ねすぎない。メロディとベースは、離れる向き（反行）に動かすとすっきりする。
- 伴奏の和音（弦・パッド・ピアノ）は、コードが変わるたびに全部の音が跳ばないように、共通の音は動かさず、ほかの音は近い高さへ動かす（ボイスリーディング）。
- グルーブ（ノリ）: 音符を機械的に並べるだけだとノリが出ない。曲の swing（0〜1）で裏拍を遅らせ（ジャズ・ブルース・ファンク 0.5〜0.7、ヒップホップ・ローファイ 0.2〜0.4、ロック・ダンス 0）、パートの push（-0.1〜0.1拍）でタイミングをずらす（スネア +0.02〜0.04＝あと乗りで重く、ハイハット -0.01〜-0.02＝前のめりで軽く、ベースはキックに合わせて 0）。ドラムは強弱が命: グリッド記法（g:x...）で X＝強、x＝ふつう、o＝弱い（ゴーストノート）を書き分け、ハイハットは表拍を強く裏拍を弱く、スネアの間に o を入れる。ビートの型は docs/sound/drum-patterns.md。
- 繊細な音にするには: amp は delicate か clean、volume は 0.04〜0.12、ピアノ・ハープ・鐘・オルゴール系で細かい音符（0.25〜0.5拍）を、拍の強弱をつけず低めの音域でゆっくり。ドラムは入れないか、ハイハットだけ小さく。パッドと合唱を薄く敷く。
- 音割れを避ける: 全パートの volume を足した値が大きすぎないようにする（歪みギター2本＋ドラム＋ベースで合計 0.7 前後まで）。出口に安全装置（リミッターと最後のソフトクリップ）はあるが、頼りすぎず、書き出した WAV のピークが -1dBFS 以下であることを確かめる。
- 入り方は「編曲家として」の中から曲ごとに選ぶ（小さく始めるのは選択肢の1つ）。途中で一度ドラムを抜いて静かにしてから、最後のサビで全部を戻す。ベースは根音だけでなく、5度・オクターブ・10度を行き来し、小節の最後で次のコードへ向かう音を入れると、メロディのように動く。
## 形式・ループ・主題（任意の項目）
- form: 形式の略記。"AABA"・"ABAC"・"rondo"・"blues12"・"sawtooth" など。{ pattern, unit, kinds, bars, chords, key, quickChange, laps } で細かく指定。sections と sectionChords の土台になる（自分で sections を書いたらそちらが優先）。
- laps: 曲を2〜4周に展開（"auto" は場面の標準）。2周目以降の変え方は lap2 に書く。
- loop: true／"seamless" で継ぎ目の検査が働く。{ startBar, endBar } は導入を1回だけ鳴らして、その範囲をくり返す印（ゲーム側が使う）。
- introType（I1〜I10）／outroType（E1〜E10）: 導入と終わりの型。直前の3曲と同じ型だと注意が出る。
- bossPhases: [{ id, startBar, endBar, hpBelow }]。ボスのHPが下がったら小節の頭で次の段階へ切り替える表。
- motifs／parts[].motif: 主題（docs/sound/data/motifs.json の akari・yugami・wa・kazoku・daihyo）。{ id, at: 小節番号か "chorus", transform: [...] }。
- layers の peel: true／数で、層を外から順に抜く。sections の add／gain で、そのセクションだけ層を足す・音量を変える。` + RHYTHM_GUIDE_ADDENDUM + AI_SONG_JPOP_GUIDE;

const MAX_PARTS = 32;
const DUR_RULE = /^\d+(\.\d+)?$/;

/** 奏法の記号の深さ（半音）。記号1つ＝1半音、記号のあとに「.」が付くと 0.5 半音。最大 4。 */
function semis(marks: string, ch: string): number {
  let v = 0;
  for (let i = 0; i < marks.length; i++) if (marks[i] === ch) v += marks[i + 1] === "." ? 0.5 : 1;
  return Math.min(4, v);
}

/** ビブラート記号の深さ。~. ＝0.4（弱）、~ ＝0.7、~~ ＝1、~~~ ＝1.5（ピッチベンドの揺れも自前で作る）。 */
function vibratoLevel(marks: string): number {
  const n = (marks.match(/~/g) ?? []).length;
  return n >= 3 ? 1.5 : n === 2 ? 1 : /~\./.test(marks) ? 0.4 : 0.7;
}

/** 記号の @数字（^^@0.25 など）を、直前の ^ / \\ の記号ごとに拾う。 */
function markParams(marks: string): Partial<Record<"^" | "/" | "\\" | "<", number>> {
  const out: Partial<Record<"^" | "/" | "\\" | "<", number>> = {};
  for (const m of marks.matchAll(/([\^/\\<])\.?@(\d+(?:\.\d+)?)/g)) out[m[1] as "^" | "/" | "\\" | "<"] = Number(m[2]);
  return out;
}

/** 「音名:拍」の並びを、音の列にする。まちがいは errors に足す。 */
/** AIソングの fx（beats つき）を FxSpec に直す。知らない種類は注意を出して飛ばす。 */
function parseAiFx(list: AiFx[], bpm: number, where: string, warnings: string[]): FxSpec[] {
  const out: FxSpec[] = [];
  for (const raw of list.slice(0, MAX_PARTS)) {
    if (!raw || !(FX_TYPES as readonly string[]).includes(raw.type)) {
      warnings.push(`${where}: エフェクター「${raw?.type}」は使えないので飛ばしました（使える種類: ${FX_TYPES.join("・")}）`);
      continue;
    }
    const { beats, ...rest } = raw;
    const spec = { ...rest } as FxSpec;
    if (Number.isFinite(Number(beats)) && Number(beats) > 0 && spec.ms === undefined) spec.ms = Math.min(2000, (60000 / bpm) * Number(beats));
    out.push(spec);
  }
  return out;
}

export function parseNotes(text: string, drum: boolean, errors: string[], where: string): NoteEvent[] {
  const out: NoteEvent[] = [];
  // ギャロップ・トレモロの糖衣（E2:2@gallop）を展開し、デッドノート（x）の音程に使う直前の音を覚えておく
  if (!drum) text = expandNoteSugar(text);
  let lastPitched: string | null = null;
  for (const token of text.trim().split(/\s+/).filter(Boolean)) {
    // ドラムのグリッド記法: g:x...x...  1文字が16分音符（0.25拍）。x＝打つ、X＝強く、o＝弱く（ゴーストノート）、O＝オープンハイハット（ハイハットだけ。強め）、
    // h＝半開きのハイハット（ハイハットだけ。2026-10-22 追加。鍵盤 95 の録音が無い音源ではオープンで鳴る）、. か - ＝休み
    if (drum && /^g:/i.test(token)) {
      const cells = token.slice(2);
      if (!/^[xXoOh.\-]+$/.test(cells)) {
        errors.push(`${where}: グリッドは x X o O h . - だけで書きます「${token}」`);
        continue;
      }
      for (const c of cells) {
        out.push(c === "." || c === "-" ? { note: REST, durationBeats: 0.25 } : { note: "C2", durationBeats: 0.25, ...(c === "X" ? { velocity: 1.3 } : c === "O" ? { velocity: 1.25, open: true } : c === "h" ? { velocity: 1.1, half: true } : c === "o" ? { velocity: 0.5 } : {}) });
      }
      continue;
    }
    // 三連グリッド t:  1文字＝三連の1つ（1拍＝3文字、4/4の1小節＝12文字）。docs/sound/rhythm-groove-guide.md §10
    if (drum && /^t:/i.test(token)) {
      const triplets = parseTripletGrid(token.slice(2), errors, where, token);
      if (triplets) out.push(...triplets);
      continue;
    }
    const [name, rawDur = ""] = token.split(":");
    // 長さのあとに付けられる奏法の記号: ! アクセント（強く）, 「,」 弱く, ' スタッカート（短く）, _ レガート（次の音につなげる）
    // ^. / /. \. は「半分」（1/4 音。中東・インドの微分音の近似に）。^. ＝ベンド 0.5 半音
    // 2026-10-11: ~. ＝弱いビブラート、~~~ ＝最大、< > ＝スウェル、^^@0.25 ＝ベンドの形、>D5 ＝スライドの行き先（guitar-tech.ts）
    // 2026-12-08: <@0.5 ＝スウェルの立ち上がる長さ（拍）
    // 2026-11-07: %数字 ＝ 強さを数で（100＝ふつう、130＝アクセントと同じ。1〜200）。人がたたいた演奏（Groove MIDI の強さ 0〜127）をそのまま写すため
    const m = /^(\d+(?:\.\d+)?)((?:~\.|<@\d+(?:\.\d+)?|[!,'_~*<]|>(?![A-G])|[\^/\\]\.?(?:@\d+(?:\.\d+)?)?)*)(?:%(\d{1,3}))?(?:>([A-G][#b]?-?\d))?$/.exec(rawDur);
    const dur = m ? m[1] : rawDur;
    const marks = m ? m[2] : "";
    const pct = m && m[3] ? Math.max(1, Math.min(200, Number(m[3]))) / 100 : undefined;
    const slideTo = m ? m[4] : undefined;
    const prm = markParams(marks);
    const art: Partial<NoteEvent> = {
      ...(marks.includes("!") ? { velocity: 1.3 } : marks.includes(",,") ? { velocity: 0.45 } : marks.includes(",") ? { velocity: 0.7 } : {}),
      ...(marks.includes("'") ? { gate: 0.4 } : marks.includes("_") ? { gate: 1.15 } : {}),
      // 音程と揺れの記号: ~ ビブラート（~~ で深く）、^ ベンドアップ（1つ＝半音、2つ＝全音）、/ しゃくり（下から入る）、\\ フォール（終わりで落とす）
      ...(marks.includes("*") ? { open: true } : {}),
      ...(marks.includes("~") ? { vibrato: vibratoLevel(marks) } : {}),
      ...(marks.includes("^") ? { bend: semis(marks, "^") } : {}),
      ...(marks.includes("/") ? { scoop: semis(marks, "/") } : {}),
      ...(marks.includes("\\") ? { fall: semis(marks, "\\") } : {}),
      ...(prm["^"] !== undefined && prm["^"] > 0 && prm["^"] <= 4 ? { bendT: prm["^"] } : {}),
      ...(prm["/"] !== undefined && prm["/"] > 0 && prm["/"] <= 2 ? { scoopT: prm["/"] } : {}),
      ...(prm["\\"] !== undefined && prm["\\"] >= 0.05 && prm["\\"] <= 0.95 ? { fallAt: prm["\\"] } : {}),
      ...(marks.includes("<") ? { swell: 1 as const } : marks.includes(">") ? { swell: -1 as const } : {}),
      // <@拍: 立ち上がる長さ（拍）。書かなければ、音の長さいっぱいをかけて立ち上がる（2026-12-08 追加。アルペジオを1音ずつ膨らませるため）
      ...(prm["<"] !== undefined && prm["<"] > 0 && prm["<"] <= 8 ? { swellT: prm["<"] } : {}),
      ...(pct !== undefined ? { velocity: pct } : {}),
    };
    const beats = Number(dur);
    if (!dur || !DUR_RULE.test(dur) || !(beats > 0) || beats > 64) {
      errors.push(`${where}: 拍が読めません「${token}」`);
      continue;
    }
    if (name === "R" || name === "r") {
      out.push({ note: REST, durationBeats: beats });
    } else if (!drum && (name === "x" || name === "X")) {
      // デッドノート（音程のない「チッ」）: 直前の音を低くした、弱くて短い音
      out.push(deadNoteEvent(deadNoteName(lastPitched), beats, marks));
    } else if (drum) {
      // タム(tom)だけは音名(A2〜C4)で高さを選べる（C4 高い → A2 低い）。ほかのドラムでは高さは使われない
      const tomPitch = /^[A-G][b#]?[0-9]$/.test(name);
      if (name !== "x" && name !== "X" && name !== "o" && !tomPitch) {
        errors.push(`${where}: ドラムは x か R で書きます（タムは A3 のような音名でもよい）「${token}」`);
        continue;
      }
      out.push({ note: tomPitch ? name : "C2", durationBeats: beats, ...(name === "X" ? { velocity: 1.3 } : name === "o" ? { velocity: 0.5 } : {}), ...(art.velocity ? { velocity: art.velocity } : {}), ...(art.open ? { open: true } : {}) });
    } else {
      try {
        const midi = noteNameToMidi(name);
        if (midi < 12 || midi > 108) throw new Error("range");
        let slide: number | undefined;
        if (slideTo) {
          const d = noteNameToMidi(slideTo) - midi;
          if (d === 0 || Math.abs(d) > 12) errors.push(`${where}: スライドの行き先は ±12 半音までです「${token}」`);
          else slide = d;
        }
        out.push({ note: name, durationBeats: beats, ...art, ...(slide !== undefined ? { slide } : {}) });
        lastPitched = name;
      } catch {
        errors.push(`${where}: 音名が読めません「${token}」（例 C4, F#3, Bb5）`);
      }
    }
  }
  return out;
}

/** 音の列を、ちょうど total 拍にする（短ければくり返し、長ければ切る）。 */
export function fitToLength(events: NoteEvent[], total: number): NoteEvent[] {
  const len = events.reduce((s, e) => s + e.durationBeats, 0);
  if (len <= 0) return [{ note: REST, durationBeats: total }];
  const out: NoteEvent[] = [];
  let at = 0;
  let i = 0;
  while (at < total - 1e-6) {
    const e = events[i % events.length];
    const dur = Math.min(e.durationBeats, total - at);
    // 2026-12-24: 残りが1ティック（1/480拍）より短いときは、音を鳴らさずに休みで埋める。
    // 3連符の長さ（0.333333）は、小数6けたに丸めてあるので、足していくと曲の長さに少しだけ足りなくなる（200個で 0.0002拍）。
    // その端数を「型のはじめの音」で埋めていたので、書いていない音が、曲のいちばん終わりに1つ鳴っていた（止める合図も効かない）
    const sliver = total - at < 1 / 480 && e.note !== REST;
    out.push(sliver ? { note: REST, durationBeats: Math.round(dur * 1e6) / 1e6 } : { ...e, durationBeats: Math.round(dur * 1e6) / 1e6 });
    at += dur;
    i++;
  }
  return out;
}

/** 音の伸び（gate）を、休符以外の音に付ける。1・未指定なら何もしない。 */
export function applySustain(events: NoteEvent[], sustain: number): NoteEvent[] {
  if (!Number.isFinite(sustain) || sustain === 1) return events;
  const gate = Math.max(0.2, Math.min(3, sustain));
  return events.map((e) => (e.note === REST || e.gate !== undefined ? e : { ...e, gate }));
}

/** 単音の楽器として、伸ばした音（gate）が次の音の始まりを越えないように切る（休符の前の音はそのまま伸びる）。 */
export function applyMono(events: NoteEvent[]): NoteEvent[] {
  const starts: number[] = [];
  let pos = 0;
  for (const e of events) { starts.push(pos); pos += e.durationBeats; }
  return events.map((e, i) => {
    if (e.note === REST || !(e.durationBeats > 0)) return e;
    let j = i + 1;
    while (j < events.length && events[j].note === REST) j++;
    if (j >= events.length) return e;
    // 休符をはさむときも、次の音の頭までで止める（休符の間は伸びて余韻が残る）。2026-10-23 人間（14）「Aメロ〜Bメロのリードに2〜3か所、謎の歪の濁り」:
    //   「F#5:1 R:1 → E4」のように休符が伸ばした長さより短いと、前の音が次の音に重なり、歪みの中で7度がぶつかっていた
    const room = (starts[j] - starts[i]) / e.durationBeats;
    const gate = e.gate ?? 1;
    return gate > room * 0.98 ? { ...e, gate: Math.max(0.2, Math.round(room * 0.98 * 1000) / 1000) } : e;
  });
}

/** AIソングを確かめて、曲（Score）に組み立てる。おかしなところがあれば、全部まとめてエラーにする。 */
/** フレーズごとの強弱（出だし 0.88 → 山 1.1 → 終わり 0.8）を、休符以外の音の強さに掛ける。 */
export function applyPhrase(events: NoteEvent[], phraseBeats: number): NoteEvent[] {
  if (!Number.isFinite(phraseBeats) || phraseBeats < 2) return events;
  const len = Math.min(32, phraseBeats);
  let pos = 0;
  return events.map((e) => {
    const x = (pos % len) / len;
    pos += e.durationBeats;
    if (e.note === REST) return e;
    const g = x < 0.7 ? 0.88 + 0.22 * (x / 0.7) : 1.1 - 0.3 * ((x - 0.7) / 0.3);
    return { ...e, velocity: Math.round((e.velocity ?? 1) * g * 1000) / 1000 };
  });
}

/** 曲の起伏: 出だしを小さく始め、中盤で一度引いてから戻す。 */
/** drumMix の値を、使える範囲に直す（kick・snare・hat・tom・crash だけ。level 0〜1.5、pan -1〜1、reverb 0〜1）。 */
function drumMixOf(raw: unknown): Score["drumMix"] | undefined {
  if (!raw || typeof raw !== "object") return undefined;
  const out: NonNullable<Score["drumMix"]> = {};
  for (const k of ["kick", "snare", "hat", "tom", "crash"] as const) {
    const v = (raw as Record<string, Record<string, unknown> | undefined>)[k];
    if (!v || typeof v !== "object") continue;
    const cfg: { level?: number; pan?: number; reverb?: number; spread?: number; tune?: number } = {};
    if (v.level !== undefined && Number.isFinite(Number(v.level))) cfg.level = Math.max(0, Math.min(1.5, Number(v.level)));
    if (v.pan !== undefined && Number.isFinite(Number(v.pan))) cfg.pan = Math.max(-1, Math.min(1, Number(v.pan)));
    if (v.reverb !== undefined && Number.isFinite(Number(v.reverb))) cfg.reverb = Math.max(0, Math.min(1, Number(v.reverb)));
    if (k === "tom" && v.spread !== undefined && Number.isFinite(Number(v.spread))) cfg.spread = Math.max(0, Math.min(1, Number(v.spread)));
    if (v.tune !== undefined && Number.isFinite(Number(v.tune))) cfg.tune = Math.max(-6, Math.min(6, Number(v.tune)));
    if (Object.keys(cfg).length) out[k] = cfg;
  }
  return Object.keys(out).length ? out : undefined;
}

export function applyArc(tracks: Track[], total: number, beats: number): Track[] {
  const intro = Math.min(beats * 4, total / 8);
  const duckFrom = total * 0.5;
  const duckTo = total * 0.625;
  const gain = (pos: number): number => {
    if (pos < intro) return 0.55 + 0.45 * (pos / intro);
    if (pos >= duckFrom && pos < duckTo) return 0.75;
    return 1;
  };
  return tracks.map((t) => {
    let pos = 0;
    return { ...t, notes: t.notes.map((n) => { const out = { ...n, velocity: (n.velocity ?? 1) * gain(pos) }; pos += n.durationBeats; return out; }) };
  });
}

export function aiSongToScore(input: unknown): { score: Score; song: AiSong; warnings: string[] } {
  const errors: string[] = [];
  const warnings: string[] = [];
  if (!input || typeof input !== "object") throw new Error("AIソングのJSONではありません");
  // Am*2・sectionChords・atBar の転調・loopTail をふつうの形に直し、場面プリセット（scene）の既定値を入れる
  const song = applyJpopSong(applyScene(prepareSong(expandSongExtras(input as AiSong, warnings), warnings), warnings), warnings);
  // ギターの音色プリセット（guitarTone）を、パートに書かれていない項目だけ入れる（guitar-tones.ts）
  if (Array.isArray(song.parts)) {
    song.parts = song.parts.map((p, i) => applyGuitarTone(p as unknown as Record<string, unknown>, `parts[${i}]`, warnings) as unknown as AiPart);
    if (song.autoScoop === undefined && song.parts.some((p) => p.guitarTone && GUITAR_TONES[p.guitarTone]?.noScoop)) song.autoScoop = false;
    // 2026-10-21: DI で鳴らす前提の音色（loud-*）があれば、曲に diGuitar を入れ、ギターの自動の揺れを止める
    const diTone = song.parts.map((p) => (p.guitarTone ? GUITAR_TONES[p.guitarTone]?.di : undefined)).find(Boolean);
    if (diTone && song.diGuitar === undefined) song.diGuitar = diTone;
    if (diTone && song.guitarWobble === undefined) song.guitarWobble = false;
  }
  const bpm = Math.round(Number(song.bpm));
  if (!(bpm >= 40 && bpm <= 260)) errors.push(`bpm は 40〜260 にしてください（${song.bpm}）`);
  if (!beatsOk(song.beats)) errors.push(`beats は ${MIN_BEATS}〜${MAX_BEATS} の整数にしてください（${song.beats}）`);
  const repeats = Math.round(Number(song.repeats));
  if (!(repeats >= 1 && repeats <= 32)) errors.push(`repeats は 1〜32（${song.repeats}）`);
  if (!Array.isArray(song.parts)) errors.push("parts がありません");
  if (errors.length) throw new Error(errors.join("\n"));

  const feel: NewSongFeel = (NEW_SONG_FEELS as readonly string[]).includes(song.feel) ? song.feel : "pop";
  let base: Score;
  try {
    base = buildNewSong({ bpm, beats: Number(song.beats), chords: song.chords, barsPerChord: song.barsPerChord === 2 ? 2 : 1, repeats, feel, leadInstrument: "lead", approach: song.bassApproach === true, ...(Number.isFinite(Number(song.ghostDensity)) && song.ghostDensity !== undefined ? { ghostDensity: Number(song.ghostDensity) } : Number(song.human) > 0 ? { ghostDensity: Math.min(1, 0.4 + 0.5 * Number(song.human)) } : {}) });
  } catch (e) {
    throw new Error(`chords: ${(e as Error).message}`);
  }
  const total = base.tracks[0].notes.reduce((s, n) => s + n.durationBeats, 0);
  let accompaniment = song.autoAccompaniment ? base.tracks.slice(0, -1) : [];
  // セクション編曲: 導入・Aメロ・Bメロ・サビ・間奏…ごとに、自動の伴奏の楽器と強さを変える
  const beatsPerBar = Number(song.beats);
  const totalBars = Math.round(total / beatsPerBar);
  // 拍子のまとまり（grouping）: 自動伴奏のドラムを、まとまりの頭に合わせる
  const grouping = parseGrouping(song.grouping, beatsPerBar, warnings);
  if (grouping && accompaniment.length) accompaniment = applyGroupingToDrums(accompaniment, grouping, beatsPerBar);
  let sectionList: Section[] | undefined;
  const sectionsSpec = song.sections ?? (song.scene ? "scene" : undefined);
  if (sectionsSpec === "scene") sectionList = sceneSections(song.scene, totalBars);
  else if (song.sections === "auto") sectionList = autoSections(totalBars);
  else if (Array.isArray(song.sections)) sectionList = parseSections(song.sections, warnings);
  if (sectionList?.length) {
    const fitted = fitSections(sectionList, totalBars);
    if (fitted.warning && sectionsSpec !== "scene") warnings.push(fitted.warning);
    sectionList = fitted.sections;
  } else sectionList = undefined;
  const hasPartSections = Array.isArray(song.parts) && song.parts.some((p) => p?.sections && typeof p.sections === "object");
  if (!sectionList && (hasPartSections || song.modulate?.at || song.energy !== undefined)) {
    sectionList = autoSections(totalBars);
    warnings.push("parts[].sections / energy / modulate.at を使うには sections（または scene）が必要です。sections: \"auto\" として扱いました");
  }
  const arrange: ArrangeOptions = {
    ...(song.bassDensity === true ? { bassDensity: true } : {}),
    ...(song.layers ? { layers: parseLayers(song.layers, warnings) } : {}),
    ...(song.occurrence === true ? { occurrence: true } : {}),
    ...(Array.isArray(song.crashAt) ? { crashAt: song.crashAt.filter((x): x is CrashAt => SECTION_KINDS.includes(x as SectionKind) || x === "last" || x === "afterBridge") } : {}),
    ...(sectionList && song.energy !== undefined ? { perSection: parseEnergy(song.energy, song.energyOrder, sectionList.length, warnings) } : {}),
  };
  // セクションごとのハイハット（drumGenre の型。applySections の前に作り直して、出し入れ・つなぎはあとの処理に任せる）
  if (song.hihatBySection === true) {
    if (sectionList && song.drumGenre && DRUM_GENRES[song.drumGenre]) accompaniment = applyHihatSections(accompaniment, sectionList, beatsPerBar, song.drumGenre);
    else warnings.push("hihatBySection には sections（または scene）と、使える drumGenre が要ります。無視しました");
  }
  // トラップのロール（自動伴奏のハイハット。手書きのハイハットのパートは下で）
  const rollOpts = song.trapRolls ? (typeof song.trapRolls === "object" ? song.trapRolls : {}) : null;
  if (rollOpts && accompaniment.length) accompaniment = applyTrapRolls(accompaniment, beatsPerBar, rollOpts);
  if (sectionList && accompaniment.length) accompaniment = applySections(accompaniment, sectionList, beatsPerBar, song.fills !== false, arrange);
  if (sectionList) warnings.push(...checkArrangement(sectionList, beatsPerBar, arrange, song.sections !== "auto"));
  // ループ検査: "loop" を書いた曲だけ（最後の強さ・最後のコード・長音で終わる・8の倍数・同じ8小節・1周の秒数）
  if (isLoopSpec(song.loop)) {
    warnings.push(...checkLoop({ loop: song.loop, bpm, beatsPerBar, totalBars, barChords: barChordsOf(song.chords, song.barsPerChord, repeats), sections: sectionList, arrange, energy: song.energy, scene: song.scene, parts: Array.isArray(song.parts) ? song.parts.map((p) => ({ notes: String(p?.notes ?? ""), instrument: p?.instrument })) : [], loopTail: song.loopTail }));
  }
  // 転調: atBar 以降の音を半音ずらす（自動の伴奏と手書きパート。ドラムは動かさない）
  const modulation = song.modulate ? resolveModulate(song.modulate, sectionList, beatsPerBar, totalBars, warnings) : null;
  if (modulation) accompaniment = accompaniment.map((t) => transposeTrack(t, modulation.semitones, modulation.atBeat));
  const mutes = sectionList ? muteRanges(sectionList, beatsPerBar) : [];

  // パートの展開（ストローク・エコー・自動ダブル・ドローン・リズムの型・音階への補正）。増えたパートは 8 パートの数に入れない
  const songScale = readSongScale(song.scale, song.tonic, warnings);
  const chordBars = chordBarsOf(song.chords, song.barsPerChord === 2 ? 2 : 1, repeats);
  const expandCtx: ExpandCtx = { bpm, beatsPerBar, totalBeats: total, chordBars, tonic: songScale ? songScale.tonic : song.tonic ? readSongScale("ionian", song.tonic, warnings)?.tonic ?? null : null, scale: songScale, sections: sectionList };
  if (Array.isArray(song.parts)) song.parts = song.parts.map((p, i) => {
    const to = p && typeof p.amp === "string" ? NAM_AMP_REDIRECT[p.amp] : undefined;
    if (!to) return p;
    warnings.push(`parts[${i}]: アンプ「${p.amp}」は使えなくなったので「${to}」にしました（入手元の規約のため外しました）`);
    return { ...p, amp: to } as AiPart;
  });
  // 2026-10-21 人間「歪強くて少し割れてるような感じに聞こえた部分があるかも」「1と2両方試そう」:
  //   和音（ストローク・カッティング）を歪みに通すと、音どうしがぶつかって割れたように聞こえる。本物のギタリストと同じく、和音のパートはアンプへの入力を下げる。聞き比べ（直す前・6割・4割）で人間「4割だね」→ 標準 0.4。
  //   パートに chordGain（0.2〜1）を書けばその値、chordGain: 1 で下げない
  const DIST_AMPS = new Set(["namA", "namB", "namDD", "namJVM", "namJVM2", "overdrive", "distortion", "metal", "prs", "crunch", "hardrock", "punk", "fuzz", "shoegaze", "loudmetal", "loudrock", "lead", "modernHigh"]);
  if (Array.isArray(song.parts)) song.parts = song.parts.map((p) => {
    if (!p || !p.strum || typeof p.amp !== "string" || !DIST_AMPS.has(p.amp)) return p;
    const k = Number.isFinite(Number(p.chordGain)) && p.chordGain !== undefined ? Math.max(0.2, Math.min(1, Number(p.chordGain))) : 0.4;
    // 入力を下げた分だけ音が小さくなり、ゲートが音の途中で閉じてバタつく（試聴セットのカッティングで見つかった）ので、和音のパートはゲートも浅くする
    const gate = Number(p.ampGate) > 0 ? { ampGate: Math.round(Number(p.ampGate) * k) } : {};
    return k >= 1 ? p : ({ ...p, ...gate, ampDrive: Math.round((Number(p.ampDrive) > 0 ? Number(p.ampDrive) : 1) * k * 1000) / 1000 } as AiPart);
  });
  const partList = Array.isArray(song.parts) ? expandParts(song.parts, expandCtx, warnings, DRUMS) : song.parts;
  const parts: Track[] = [];
  const explicitPush = new Set<Track>();
  const handRoles: string[] = [];
  const articulationFlags: boolean[] = [];
  const modulatedFlags: boolean[] = [];
  partList.forEach((p, i) => {
    const where = `parts[${i}]（${p?.role ?? p?.instrument ?? "?"}）`;
    if (!p || !(p.instrument in AI_INSTRUMENTS)) {
      errors.push(`${where}: 楽器が一覧にありません（${p?.instrument}）`);
      return;
    }
    const drum = DRUMS.has(p.instrument);
    let events = parseNotes(String(p.notes ?? ""), drum, errors, where);
    // 楽器らしい奏法の自動付与（autoArticulation）と、息継ぎ（breath）
    const wantArt = !drum && (p.autoArticulation ?? song.autoArticulation === true);
    if (wantArt) events = autoArticulation(events, p.instrument, String(p.role ?? ""), `${song.title}|${i}`);
    if (!drum && (p.legato || p.ghost)) events = applyGuitarEvents(events, p, `${song.title}|${i}`);
    if (p.breath && !drum) {
      if (BREATH_INSTRUMENTS.has(p.instrument)) events = applyBreath(events, bpm, typeof p.breath === "number" ? Math.max(2, p.breath) : 6);
      else warnings.push(`${where}: breath は息の楽器（${[...BREATH_INSTRUMENTS].join("・")}）のパートに書いてください`);
    }
    const length = events.reduce((s, e) => s + e.durationBeats, 0);
    if (length > total + 1e-6) warnings.push(`${where}: 曲の長さ（${total}拍）より長いので、${length}拍のうち後ろを切りました`);
    if (p.amp && !AI_AMPS.has(p.amp)) warnings.push(`${where}: アンプ「${p.amp}」は使えないので、おまかせ（auto）にしました`);
    const amp: AmpSetting | undefined = p.amp && p.amp in NAM_AMPS
      ? { type: "nam", model: NAM_AMPS[p.amp as AiNamAmp], cab: (["closed", "open", "dark", "bright"].includes(String(p.ampCab)) ? String(p.ampCab) : "closed") as "closed", mic: "center", ...ampStages(p), ...(typeof p.ampCabIr === "string" && p.ampCabIr ? { cabIr: p.ampCabIr } : {}), ...(Number.isFinite(Number(p.ampTone)) && p.ampTone !== undefined ? { tone: Math.max(-12, Math.min(6, Number(p.ampTone))) } : {}), ...(Number(p.ampDrive) > 0 ? { drive: Math.min(6, Number(p.ampDrive)) } : {}), ...(Number.isFinite(Number(p.ampLevel)) && Number(p.ampLevel) > 0 ? { level: Math.min(1.5, Number(p.ampLevel)) } : {}) }
      : p.amp && p.amp !== "auto" && AI_AMPS.has(p.amp) ? { type: p.amp as AmpSetting["type"], ...(Number(p.ampDrive) > 0 ? { drive: Math.min(2, Number(p.ampDrive)) } : {}), ...(Number(p.ampLevel) > 0 ? { level: Math.min(1.5, Number(p.ampLevel)) } : {}), ...(Number.isFinite(Number(p.ampTone)) && p.ampTone !== undefined ? { tone: Math.max(-12, Math.min(6, Number(p.ampTone))) } : {}), ...(typeof p.ampCabIr === "string" && p.ampCabIr ? { cabIr: p.ampCabIr } : {}), ...ampStages(p) } : undefined;
    const patchKey = p.patch ? String(p.patch) : "";
    if (patchKey && !(patchKey in SYNTH_PATCHES)) warnings.push(`${where}: シンセ音色「${patchKey}」は使えないので、楽器の音にしました`);
    // 2026-10-21 パートごとのギターの録音（di）: 作曲ソフトが使う曲だけ重ねる録音の番号（tools/composer/entry.ts の part-di-*）
    const DI_PROGRAMS: Record<string, number> = { emily: 112, fsbs: 113, shiny: 114, gretsch: 31, hofner: 23 };
    const program = !drum && patchKey in SYNTH_PATCHES ? SYNTH_PATCHES[patchKey] : !drum && p.di && p.di in DI_PROGRAMS ? DI_PROGRAMS[p.di] : undefined;
    const partSpec: PartSectionSpec | undefined = p.sections ? parsePartSections(p.sections, where, warnings) : undefined;
    const arranged = (notes: NoteEvent[]): NoteEvent[] => {
      let ns = notes;
      if (partSpec && sectionList) ns = applyPartSections(ns, sectionList, beatsPerBar, partSpec, drum);
      if (Array.isArray(p.barGain) && p.barGain.length) {
        let pos = 0;
        ns = ns.map((n) => {
          const g = Number(p.barGain![Math.floor((pos + 1e-9) / beatsPerBar)]);
          pos += n.durationBeats;
          // 2026-10-30: 強さが 2 を超えると velocityScale が「MIDI の数字（0〜127）」とみなして 1/100 にしてしまい、
          // barGain を大きくした小節がほぼ無音になっていた（ケルト100曲の 004・007・010 の前奏）。2 で止める
          return n.note === REST || !Number.isFinite(g) || g === 1 ? n : { ...n, velocity: Math.min(2, (n.velocity ?? 1) * Math.max(0, g)) };
        });
      }
      if (mutes.length && p.keepBreak !== true) ns = applyMutesToNotes(ns, mutes);
      return ns;
    };
    const track: Track = {
      waveform: drum ? "square" : "sawtooth",
      ...(program !== undefined ? { program } : {}),
      instrument: p.instrument,
      volume: Math.max(0.02, Math.min(0.5, Number(p.volume) || 0.2)),
      pan: Math.max(-1, Math.min(1, Number(p.pan) || 0)),
      ...(amp ? { amp } : {}),
      ...(Number(p.push) ? { push: Math.max(-0.1, Math.min(0.1, Number(p.push))) } : {}),
      ...trackRhythmFields(p),
      ...(!drum && Number.isFinite(Number(p.reverb)) && p.reverb !== undefined ? { reverb: Math.max(0, Math.min(1, Number(p.reverb))) } : {}),
      ...(!drum && Number.isFinite(Number(p.chorus)) && p.chorus !== undefined ? { chorus: Math.max(0, Math.min(1, Number(p.chorus))) } : {}),
      ...(!drum && p.noRestrike === true ? { noRestrike: true } : {}),
      ...(Number.isFinite(Number(p.gainDb)) && Number(p.gainDb) !== 0 && p.gainDb !== undefined ? { gainDb: Math.max(-12, Math.min(18, Number(p.gainDb))) } : {}),
      ...(Array.isArray(p.fx) && p.fx.length ? (() => { const f = parseAiFx(p.fx, bpm, where, warnings); return f.length ? { fx: f } : {}; })() : {}),
      ...(!drum && Number(p.bright) ? { bright: Math.max(-1, Math.min(0.5, Number(p.bright))) } : {}),
      ...(!drum && Number(p.duck) > 0 ? { duck: Math.min(0.95, Number(p.duck)) } : {}),
      ...(!drum ? partTrackExtras(p, chordBars, beatsPerBar) : {}),
      ...(!drum && p.surge && typeof p.surge === "object" ? { surge: p.surge } : {}),
      notes: arranged(((ev: NoteEvent[]) => (!drum && p.mono === true ? applyMono(ev) : ev))(applySustain(drum ? fitToLength(events, total) : applyPhrase(shiftEvents(fitToLength(events, total), Number(p.shift)), Number(p.phrase)), drum ? 1 : Number(p.sustain)))),
    };
    if (rollOpts && p.instrument === "hihat") track.notes = arranged(applyTrapRolls([{ ...track, notes: applySustain(fitToLength(events, total), 1) }], beatsPerBar, rollOpts)[0].notes);
    handRoles.push(String(p.role ?? p.instrument));
    articulationFlags.push(wantArt);
    modulatedFlags.push(!!modulation && p.modulate !== false);
    const placed = modulation && p.modulate !== false ? transposeTrack(track, modulation.semitones, modulation.atBeat) : track;
    if (p.push !== undefined || p.pushMs !== undefined) explicitPush.add(placed);
    parts.push(placed);
    if (p.instrument === "kick" && p.trigger) {
      const kind = p.trigger === "punch" || p.trigger === "knock" || p.trigger === "tack" ? p.trigger : "tack";
      const key = kind === "punch" ? "C1" : kind === "knock" ? "C3" : "C2";
      const tv = Number(p.triggerVolume) > 0 ? Number(p.triggerVolume) : placed.volume * 0.6;
      const trig: Track = { ...placed, waveform: "sawtooth", instrument: "kickTrigger", program: SYNTH_PATCHES.kickTrigger, volume: Math.max(0.02, Math.min(0.5, tv)), pan: 0, notes: placed.notes.map((n) => (n.note === REST ? n : { ...n, note: key })) };
      parts.push(trig);
      handRoles.push("バスドラのトリガー"); articulationFlags.push(false); modulatedFlags.push(false);
    }
  });
  if (errors.length) throw new Error(errors.join("\n"));
  if (parts.length === 0 && accompaniment.length === 0) throw new Error("パートがありません");
  // 奏法（ピアノ・ハープの最高音）と、楽器・音階の点検（手書きのパートだけ。自動の伴奏は見ない）
  const handParts = accentTopNotes(parts, articulationFlags);
  const named = handParts.map((t, i) => ({ ...t, role: handRoles[i] }));
  if (song.instrumentCheck === true) warnings.push(...checkInstrumentUsage(named, bpm, beatsPerBar));
  if (songScale) {
    const mod = modulation ? { semitones: modulation.semitones, atBeat: modulation.atBeat } : null;
    for (const group of [true, false]) {
      const list = named.filter((_, i) => modulatedFlags[i] === group);
      if (list.length) warnings.push(...checkScaleUsage(list, songScale.scale, songScale.tonic, { beatsPerBar, modulate: group ? mod : null }));
    }
    const sceneWarning = song.scene ? sceneScaleWarning(String(song.scene), songScale.scale) : null;
    if (sceneWarning) warnings.push(sceneWarning);
  }
  const all = applyGrooveFeel([...accompaniment, ...handParts], song, explicitPush, warnings);
  const tracks = song.dynamics === "natural" ? applyNaturalDynamics(all, total, Number(song.beats)) : song.dynamics === true ? applyArc(all, total, Number(song.beats)) : all;
  // ジャンルの推奨 drumMix（drumGenre）に、曲に書かれた drumMix を重ねる（書かれた太鼓が優先）
  const own = drumMixOf(song.drumMix);
  const preset = song.drumGenre ? drumMixFor(song.drumGenre) : undefined;
  if (song.drumGenre && !preset) warnings.push(`drumGenre「${song.drumGenre}」は使えません（${Object.keys(DRUM_GENRES).join("・")}）`);
  const mergedDrumMix = preset || own ? { ...(preset ?? {}), ...(own ?? {}) } : undefined;
  const tempoMap = resolveTempoMap({ ...song, bpm }, { beatsPerBar, totalBars, sections: sectionList, warnings });
  // 曲の付随情報（ループ点・導入／終わりの型・ボスの段階・主題ID）。何も書いていなければ付けない
  if (Array.isArray(song.motifs)) for (const id of song.motifs) if (!getMotif(String(id))) warnings.push(`motifs: 主題「${String(id)}」が台帳（docs/sound/data/motifs.json）にありません`);
  const meta = buildSongMeta({ form: song.form, loop: song.loop, introType: song.introType, outroType: song.outroType, bossPhases: song.bossPhases, motifs: Array.isArray(song.motifs) ? song.motifs.map(String) : undefined, laps: typeof song.laps === "number" ? song.laps : undefined }, { totalBars, beatsPerBar, bpm, sections: sectionList }, warnings);
  const score: Score = {
    ...(meta ? { meta } : {}),
    tempoBpm: bpm, loop: true, drumKit: base.drumKit,
    // 4拍子以外は拍子を書く（作曲ソフトの小節線・MIDIの拍子記号が合う）。4拍子は今までどおり省略
    ...(Number(song.beats) !== 4 ? { timeSig: { num: Number(song.beats), den: 4 } } : {}), tone: ["rock", "metal", "prs"].includes(song.tone) ? song.tone : "rock",
    ...(Number(song.swing) > 0 ? { swing: Math.min(1, Number(song.swing)) } : song.swing === undefined && song.drumGenre && swingForGenre(song.drumGenre, bpm) > 0 ? { swing: swingForGenre(song.drumGenre, bpm) } : song.swing === undefined && base.swing ? { swing: base.swing } : {}),
    ...(Number(song.human) > 0 ? { human: Math.min(1, Number(song.human)) } : song.human === undefined && song.drumGenre && DRUM_GENRES[song.drumGenre] ? { human: DRUM_GENRES[song.drumGenre].human } : {}),
    ...scoreRhythmFields(song, warnings),
    ...(tempoMap ? { tempoMap } : {}),
    ...(song.autoScoop === false ? { autoScoop: false } : {}),
    ...(song.guitarWobble === false ? { guitarWobble: false } : {}),
    ...(song.echoCut === true ? { echoCut: true } : {}),
    ...(Number(song.mixRules) >= 2 ? { mixRules: Math.floor(Number(song.mixRules)) } : {}),
    ...(song.dynamics === "natural" ? { dynamicRange: "wide" as const } : {}),
    ...(Number(song.snareTune) && Number.isFinite(Number(song.snareTune)) ? { snareTune: Math.max(-6, Math.min(6, Math.round(Number(song.snareTune) * 2) / 2)) } : {}),
    ...(mergedDrumMix ? { drumMix: mergedDrumMix } : {}),
    // synth: lead／pad をシンセ音色にする。style "electro" は、実楽器版（real-edition.ts）が電子音楽の音色を生楽器に置き換えないための印
    ...(song.synth === true ? { synth: true, style: "electro" } : {}),
    ...(song.diGuitar === "emily" || song.diGuitar === "fsbs" ? { diGuitar: song.diGuitar } : {}),
    tracks,
  };
  return { score, song, warnings };
}
