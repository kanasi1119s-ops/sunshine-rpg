// サンシャイン作曲ソフト: 自動作曲＋ピアノロールでの手直し＋実楽器の音での試聴＋MIDI・プロジェクトの書き出し。
// 再生エンジン（録音音源・ギターアンプ・ドラムの仕上げ）と作曲エンジンは、ゲーム本体のものをそのまま使う。
import soundfontUrl from "../../src/audio/soundfont/game.sf3?url";
// 作曲ソフトだけで使う、もう1つの録音音源（GeneralUser GS。規約は docs/assets-credits.md。ゲームには入れていない）
import generalUserUrl from "../../assets-src/soundfont/GeneralUser-GS.sf2?url";
// ベースとドラムの追加の音源（FreePats Clean Electric Bass YR＝CC0、Muldjord Kit＝CC BY 4.0。tools/soundfont/ で作る）
import bassFingerUrl from "../../assets-src/soundfont/extra/bass-finger.sf3?url";
import bassPickUrl from "../../assets-src/soundfont/extra/bass-pick.sf3?url";
import bassRockUrl from "../../assets-src/soundfont/extra/bass-rock.sf3?url";
import drumsRockUrl from "../../assets-src/soundfont/extra/drums-rock.sf3?url";
import bassMetalUrl from "../../assets-src/soundfont/extra/bass-metal.sf3?url";
import drumsMetalUrl from "../../assets-src/soundfont/extra/drums-metal.sf3?url";
import bassJazzUrl from "../../assets-src/soundfont/extra/bass-jazz.sf3?url";
import drumsJazzUrl from "../../assets-src/soundfont/extra/drums-jazz.sf3?url";
import { SOUND_SETS, applySoundSet } from "../../src/audio/sound-sets";
import { REF_TONES, applyRefTone } from "../../src/audio/ref-tones";
import guitarGretschUrl from "../../assets-src/soundfont/extra/guitar-gretsch.sf3?url";
import guitarHofnerUrl from "../../assets-src/soundfont/extra/guitar-hofner.sf3?url";
import guitarPluckClearUrl from "../../assets-src/soundfont/extra/guitar-pluck-clear.sf3?url";
import guitarPluckSoftUrl from "../../assets-src/soundfont/extra/guitar-pluck-soft.sf3?url";
import guitarPluckMellowUrl from "../../assets-src/soundfont/extra/guitar-pluck-mellow.sf3?url";
import guitarPluckDeepUrl from "../../assets-src/soundfont/extra/guitar-pluck-deep.sf3?url";
import guitarPluckDeepAirUrl from "../../assets-src/soundfont/extra/guitar-pluck-deepair.sf3?url";
import guitarPluckWarmUrl from "../../assets-src/soundfont/extra/guitar-pluck-warm.sf3?url";
import bassJpopUrl from "../../assets-src/soundfont/extra/bass-jpop.sf3?url";
import drumsJpopUrl from "../../assets-src/soundfont/extra/drums-jpop.sf3?url";
import drumsSupraUrl from "../../assets-src/soundfont/extra/drums-supra.sf3?url";
import orchestraUrl from "../../assets-src/soundfont/extra/orchestra.sf3?url";
import pianoSalamanderUrl from "../../assets-src/soundfont/extra/piano-salamander.sf3?url";
import synthsUrl from "../../assets-src/soundfont/extra/synths.sf3?url";
import drumsMuldjordUrl from "../../assets-src/soundfont/extra/drums-muldjord.sf3?url";
import guitarFsbsDirectUrl from "../../assets-src/soundfont/extra/guitar-fsbs-direct.sf3?url";
import guitarFsbsCleanUrl from "../../assets-src/soundfont/extra/guitar-fsbs-clean-small.sf3?url";
import guitarFsbsJazzUrl from "../../assets-src/soundfont/extra/guitar-fsbs-jazz-small.sf3?url";
import guitarEmilyUrl from "../../assets-src/soundfont/extra/guitar-emily.sf3?url";
import guitarShinyUrl from "../../assets-src/soundfont/extra/guitar-shiny.sf3?url";
import guitarShinyAcousticUrl from "../../assets-src/soundfont/extra/guitar-shiny-acoustic.sf3?url";
import guitarNylonUrl from "../../assets-src/soundfont/extra/guitar-nylon-spanish.sf3?url";
import bassGrowlyUrl from "../../assets-src/soundfont/extra/bass-growly.sf3?url";
import bassUprightUrl from "../../assets-src/soundfont/extra/bass-upright.sf3?url";
import drumsRockAuxUrl from "../../assets-src/soundfont/extra/drums-rock-aux.sf3?url";
import drumsMuldjordAuxUrl from "../../assets-src/soundfont/extra/drums-muldjord-aux.sf3?url";
import drumsJpopAuxUrl from "../../assets-src/soundfont/extra/drums-jpop-aux.sf3?url";
import drumsMetalAuxUrl from "../../assets-src/soundfont/extra/drums-metal-aux.sf3?url";
import drumsJazzAuxUrl from "../../assets-src/soundfont/extra/drums-jazz-aux.sf3?url";
import drumsSupraAuxUrl from "../../assets-src/soundfont/extra/drums-supra-aux.sf3?url";
import fxCymbalRealUrl from "../../assets-src/soundfont/extra/fx-cymbal-real.sf3?url";
import guitarFxEgiptUrl from "../../assets-src/soundfont/extra/guitar-fx-egipt.sf3?url";
import bassBnbUrl from "../../assets-src/soundfont/extra/bass-bnb-finger.sf3?url";
import bassBnbLoudUrl from "../../assets-src/soundfont/extra/bass-bnb-loud.sf3?url";
import drumsCrocellUrl from "../../assets-src/soundfont/extra/drums-crocell.sf3?url";
import drumsCrocellAuxUrl from "../../assets-src/soundfont/extra/drums-crocell-aux.sf3?url";
import drumsCrocellPunchUrl from "../../assets-src/soundfont/extra/drums-crocell-punch.sf3?url";
import drumsCrocellPunchHeavyUrl from "../../assets-src/soundfont/extra/drums-crocell-punch-heavy.sf3?url";
import drumsCrocellWarmUrl from "../../assets-src/soundfont/extra/drums-crocell-warm.sf3?url";
import drumsNakedUrl from "../../assets-src/soundfont/extra/drums-naked.sf3?url";
import drumsNakedPunchUrl from "../../assets-src/soundfont/extra/drums-naked-punch.sf3?url";
import drumsNakedPunchFsUrl from "../../assets-src/soundfont/extra/drums-naked-punch-fs.sf3?url";
import drumsNakedPunchStackUrl from "../../assets-src/soundfont/extra/drums-naked-punch-stack.sf3?url";
import pianoUprightUrl from "../../assets-src/soundfont/extra/piano-upright-kw.sf3?url";
import pianoUprightBrightUrl from "../../assets-src/soundfont/extra/piano-upright-kw-bright.sf3?url";
import epianoCp80Url from "../../assets-src/soundfont/extra/epiano-cp80.sf3?url";
import epianoWurlitzerUrl from "../../assets-src/soundfont/extra/epiano-wurlitzer-ep200.sf3?url";
import epianoPianetUrl from "../../assets-src/soundfont/extra/epiano-pianet-t.sf3?url";
import organDrawbarUrl from "../../assets-src/soundfont/extra/organ-drawbar.sf3?url";
import organPercUrl from "../../assets-src/soundfont/extra/organ-percussive.sf3?url";
import organRockUrl from "../../assets-src/soundfont/extra/organ-rock.sf3?url";
import organChurchUrl from "../../assets-src/soundfont/extra/organ-church.sf3?url";
import padNewageUrl from "../../assets-src/soundfont/extra/synth-pad-newage.sf3?url";
import padChoirUrl from "../../assets-src/soundfont/extra/synth-pad-choir.sf3?url";
import padBowedUrl from "../../assets-src/soundfont/extra/synth-pad-bowed.sf3?url";
import padSweepUrl from "../../assets-src/soundfont/extra/synth-pad-sweep.sf3?url";
import pianoYdpUrl from "../../assets-src/soundfont/extra/piano-ydp-grand.sf3?url";
import pianoHonkyUrl from "../../assets-src/soundfont/extra/piano-honkytonk.sf3?url";
import epianoFmUrl from "../../assets-src/soundfont/extra/epiano-fm-dx7.sf3?url";
import epianoFmBrightUrl from "../../assets-src/soundfont/extra/epiano-fm-bright.sf3?url";
import epianoTx81zUrl from "../../assets-src/soundfont/extra/epiano-tx81z-fm.sf3?url";
import epianoTx81zPianoUrl from "../../assets-src/soundfont/extra/epiano-tx81z-piano1.sf3?url";
import clavFmUrl from "../../assets-src/soundfont/extra/keys-clavi-tx81z.sf3?url";
import harpsFrenchUrl from "../../assets-src/soundfont/extra/harpsichord-french.sf3?url";
import harpsItalianUrl from "../../assets-src/soundfont/extra/harpsichord-italian.sf3?url";
import chimesUrl from "../../assets-src/soundfont/extra/chimes-vcsl.sf3?url";
import glassUrl from "../../assets-src/soundfont/extra/glass-water.sf3?url";
import glockUrl from "../../assets-src/soundfont/extra/glockenspiel-vcsl.sf3?url";
import vibesUrl from "../../assets-src/soundfont/extra/vibraphone-vcsl.sf3?url";
import saxTenorUrl from "../../assets-src/soundfont/extra/sax-tenor-vcsl.sf3?url";
import kalimbaVcslUrl from "../../assets-src/soundfont/extra/kalimba-vcsl.sf3?url";
import cajonUrl from "../../assets-src/soundfont/extra/cajon-vcsl.sf3?url";
const diEmilyUrl = `${guitarEmilyUrl}#p30`;   // 同じ録音を番号 30 で（埋め込みは1つ）
const diFsbsUrl = `${guitarFsbsDirectUrl}#p30`;   // 同じ録音を番号 30 で（埋め込みは1つ）
const diEmily29Url = `${guitarEmilyUrl}#p29`;   // 同じ録音を番号 29 で（埋め込みは1つ）
const diFsbs29Url = `${guitarFsbsDirectUrl}#p29`;   // 同じ録音を番号 29 で（埋め込みは1つ）
const partDiEmilyUrl = `${guitarEmilyUrl}#p112`;   // 同じ録音を番号 112 で（埋め込みは1つ）
const partDiFsbsUrl = `${guitarFsbsDirectUrl}#p113`;   // 同じ録音を番号 113 で（埋め込みは1つ）
const partDiShinyUrl = `${guitarShinyUrl}#p114`;   // 同じ録音を番号 114 で（埋め込みは1つ）
const partDiGretschUrl = `${guitarGretschUrl}#p31`;   // 同じ録音を番号 31 で（埋め込みは1つ）
const partDiHofnerUrl = `${guitarHofnerUrl}#p23`;   // 同じ録音を番号 23 で（埋め込みは1つ）
import guitarNoiseUrl from "../../assets-src/soundfont/extra/guitar-noise-emily.sf3?url";
// 2026-10-20 人間「ジャズ、ケルト音楽、電子音楽、テクノポップ、ダンスミュージック、ボカロ向けの音源も追加して」（出どころと規約は docs/assets-credits.md）
import saxAltoUrl from "../../assets-src/soundfont/extra/sax-alto-weresax.sf3?url";
import saxBariUrl from "../../assets-src/soundfont/extra/sax-bari-bear.sf3?url";
import trumpetHarmonUrl from "../../assets-src/soundfont/extra/trumpet-harmon-vsco.sf3?url";
import harpFolkUrl from "../../assets-src/soundfont/extra/harp-folk-vcsl.sf3?url";
import whistleRecUrl from "../../assets-src/soundfont/extra/whistle-recorder-vcsl.sf3?url";
import frameDrumUrl from "../../assets-src/soundfont/extra/framedrum-vcsl.sf3?url";
import bagpipeRealUrl from "../../assets-src/soundfont/extra/bagpipe-freepats.sf3?url";
import pluckEdmUrl from "../../assets-src/soundfont/extra/synth-pluck-edm.sf3?url";
import superAirUrl from "../../assets-src/soundfont/extra/synth-pad-supersaw-air.sf3?url";
// 2026-10-25 現代的なシンセ（ボカロ・J-POP・フューチャーベース向け。自作の合成。tools/soundfont/build-modern-synths.py）
import modernLeadUrl from "../../assets-src/soundfont/extra/synth-modern-lead.sf3?url";
import modernSupersawUrl from "../../assets-src/soundfont/extra/synth-modern-supersaw.sf3?url";
import fbChordUrl from "../../assets-src/soundfont/extra/synth-modern-fbchord.sf3?url";
import modernPluckUrl from "../../assets-src/soundfont/extra/synth-modern-pluck.sf3?url";
import popBellUrl from "../../assets-src/soundfont/extra/synth-modern-bell.sf3?url";
import modernBassUrl from "../../assets-src/soundfont/extra/synth-modern-bass.sf3?url";
import vocalChopUrl from "../../assets-src/soundfont/extra/synth-modern-chop.sf3?url";
import modernPadUrl from "../../assets-src/soundfont/extra/synth-modern-pad.sf3?url";
import kawaiiArpUrl from "../../assets-src/soundfont/extra/synth-modern-arp.sf3?url";
import brightLeadUrl from "../../assets-src/soundfont/extra/synth-modern-brightlead.sf3?url";
// 2026-10-25 Surge XT のリード（プロ用の無料シンセ。人間が聴いて選んだ 2・5・9・10。tools/surge/sample.py で録った）
import surgeDnaSeqUrl from "../../assets-src/soundfont/extra/surge-lead-dnaseq.sf3?url";
import surgeParaphonicUrl from "../../assets-src/soundfont/extra/surge-lead-paraphonic.sf3?url";
import surgeResofestUrl from "../../assets-src/soundfont/extra/surge-lead-resofest.sf3?url";
// 2026-10-25 Surge XT のベース（人間が聴いて 7・8・10・11・12・14・15 を選んだ。メインは 7・8。バンク 1）
import surgeBassPastyUrl from "../../assets-src/soundfont/extra/surge-bass-pasty.sf3?url";
import surgeBassAnalogBassImagedUrl from "../../assets-src/soundfont/extra/surge-bass-analog-bass-imaged.sf3?url";
import surgeBassCatBassUrl from "../../assets-src/soundfont/extra/surge-bass-cat-bass.sf3?url";
import surgeBassWarmSquareUrl from "../../assets-src/soundfont/extra/surge-bass-warm-square.sf3?url";
import surgeBassEmulationUrl from "../../assets-src/soundfont/extra/surge-bass-emulation.sf3?url";
import surgeBassPopUrl from "../../assets-src/soundfont/extra/surge-bass-pop.sf3?url";
import surgeBassModernDirtyFatUrl from "../../assets-src/soundfont/extra/surge-bass-modern-dirty-fat.sf3?url";
import stringsSpiccatoUrl from "../../assets-src/soundfont/extra/strings-spiccato-vsco.sf3?url";
import kfbSupersawUrl from "../../assets-src/soundfont/extra/kfb-supersaw.sf3?url";
import kfbSupersawSwellUrl from "../../assets-src/soundfont/extra/kfb-supersaw-swell.sf3?url";
import kfbSawStabUrl from "../../assets-src/soundfont/extra/kfb-saw-stab.sf3?url";
import kfbSquarePluckUrl from "../../assets-src/soundfont/extra/kfb-square-pluck.sf3?url";
import kfbGlockenUrl from "../../assets-src/soundfont/extra/kfb-glocken.sf3?url";
import kfbMusicBoxUrl from "../../assets-src/soundfont/extra/kfb-music-box.sf3?url";
import kfbBrightBellsUrl from "../../assets-src/soundfont/extra/kfb-bright-bells.sf3?url";
import kfbSquareLeadUrl from "../../assets-src/soundfont/extra/kfb-square-lead.sf3?url";
import kfbSineLeadUrl from "../../assets-src/soundfont/extra/kfb-sine-lead.sf3?url";
import kfbFormantLeadUrl from "../../assets-src/soundfont/extra/kfb-formant-lead.sf3?url";
import kfbSubUrl from "../../assets-src/soundfont/extra/kfb-sub.sf3?url";
import kawaiiFxUrl from "../../assets-src/soundfont/extra/kawaii-fx.sf3?url";
import ocarinaVcslUrl from "../../assets-src/soundfont/extra/ocarina-vcsl.sf3?url";
import harmonicaVcslUrl from "../../assets-src/soundfont/extra/harmonica-vcsl.sf3?url";
import tubeGlockVcslUrl from "../../assets-src/soundfont/extra/tubeglock-vcsl.sf3?url";
import wineGlassVcslUrl from "../../assets-src/soundfont/extra/wineglass-vcsl.sf3?url";
import balafonVcslUrl from "../../assets-src/soundfont/extra/balafon-vcsl.sf3?url";
import strumstickVcslUrl from "../../assets-src/soundfont/extra/strumstick-vcsl.sf3?url";
import kfbDreamLeadUrl from "../../assets-src/soundfont/extra/kfb-dream-lead.sf3?url";
import kfbWobbleLeadUrl from "../../assets-src/soundfont/extra/kfb-wobble-lead.sf3?url";
import kfbFutureSaxUrl from "../../assets-src/soundfont/extra/kfb-future-sax.sf3?url";
import kfbSupersawWideUrl from "../../assets-src/soundfont/extra/kfb-supersaw-wide.sf3?url";
import toysFxVcslUrl from "../../assets-src/soundfont/extra/toys-vcsl.sf3?url";
import kfbGrowlBassUrl from "../../assets-src/soundfont/extra/kfb-growl-bass.sf3?url";
import kfbNeuroBassUrl from "../../assets-src/soundfont/extra/kfb-neuro-bass.sf3?url";
import kfbFmBassUrl from "../../assets-src/soundfont/extra/kfb-fm-bass.sf3?url";
import kfbHooverUrl from "../../assets-src/soundfont/extra/kfb-hoover.sf3?url";
import kfbHardcoreLeadUrl from "../../assets-src/soundfont/extra/kfb-hardcore-lead.sf3?url";
import kfbRaveStabUrl from "../../assets-src/soundfont/extra/kfb-rave-stab.sf3?url";
import kfbChipLeadUrl from "../../assets-src/soundfont/extra/kfb-chip-lead.sf3?url";
import kfbTranceLeadUrl from "../../assets-src/soundfont/extra/kfb-trance-lead.sf3?url";
import kfbGlassEpUrl from "../../assets-src/soundfont/extra/kfb-glass-ep.sf3?url";
import kfbBoopsUrl from "../../assets-src/soundfont/extra/kfb-boops.sf3?url";
import kfbCharmOrganUrl from "../../assets-src/soundfont/extra/kfb-charm-organ.sf3?url";
import kfbFluteUrl from "../../assets-src/soundfont/extra/kfb-flute.sf3?url";
import kfbSparklePadUrl from "../../assets-src/soundfont/extra/kfb-sparkle-pad.sf3?url";
import kfbPowanChordUrl from "../../assets-src/soundfont/extra/kfb-powan-chord.sf3?url";
import kfbScoopChordUrl from "../../assets-src/soundfont/extra/kfb-scoop-chord.sf3?url";
import kfb808SlideUrl from "../../assets-src/soundfont/extra/kfb-808-slide.sf3?url";
import kfbMunchkinVoxUrl from "../../assets-src/soundfont/extra/kfb-munchkin-vox.sf3?url";
import kfbToyPianoUrl from "../../assets-src/soundfont/extra/kfb-toy-piano.sf3?url";
import kfbDigiMalletUrl from "../../assets-src/soundfont/extra/kfb-digi-mallet.sf3?url";
import kfbFmBellPluckUrl from "../../assets-src/soundfont/extra/kfb-fm-bell-pluck.sf3?url";
import kfbWarmDriveUrl from "../../assets-src/soundfont/extra/kfb-warm-drive.sf3?url";
import kfbReverseSwellUrl from "../../assets-src/soundfont/extra/kfb-reverse-swell.sf3?url";
import kfbTransitionFxUrl from "../../assets-src/soundfont/extra/kfb-transition-fx.sf3?url";
import kfbBendSawUrl from "../../assets-src/soundfont/extra/kfb-bend-saw.sf3?url";
import kfbMellowChordUrl from "../../assets-src/soundfont/extra/kfb-mellow-chord.sf3?url";
import kfbDropPluckUrl from "../../assets-src/soundfont/extra/kfb-drop-pluck.sf3?url";
import kfbCrushStabUrl from "../../assets-src/soundfont/extra/kfb-crush-stab.sf3?url";
import kfbLaserBlipUrl from "../../assets-src/soundfont/extra/kfb-laser-blip.sf3?url";
import kfbVowelChoirUrl from "../../assets-src/soundfont/extra/kfb-vowel-choir.sf3?url";
import kfbFilterDiveUrl from "../../assets-src/soundfont/extra/kfb-filter-dive.sf3?url";
import kfbSnapPluckUrl from "../../assets-src/soundfont/extra/kfb-snap-pluck.sf3?url";
import kfbChopAhUrl from "../../assets-src/soundfont/extra/kfb-chop-ah.sf3?url";
import kfbBellStackUrl from "../../assets-src/soundfont/extra/kfb-bell-stack.sf3?url";
import kfbSquareChordUrl from "../../assets-src/soundfont/extra/kfb-square-chord.sf3?url";
import kfbRubberBassUrl from "../../assets-src/soundfont/extra/kfb-rubber-bass.sf3?url";
import kfbTalkPluckUrl from "../../assets-src/soundfont/extra/kfb-talk-pluck.sf3?url";
import kfbSynthBrassUrl from "../../assets-src/soundfont/extra/kfb-synth-brass.sf3?url";
import kfbTapeBoxUrl from "../../assets-src/soundfont/extra/kfb-tape-box.sf3?url";
import kfbShimmerPadUrl from "../../assets-src/soundfont/extra/kfb-shimmer-pad.sf3?url";
import kfbAnalogKeysUrl from "../../assets-src/soundfont/extra/kfb-analog-keys.sf3?url";
import kfbTransitionFx2Url from "../../assets-src/soundfont/extra/kfb-transition-fx2.sf3?url";
import kfbDxTineEpUrl from "../../assets-src/soundfont/extra/kfb-dx-tine-ep.sf3?url";
import kfbDxGlassEpUrl from "../../assets-src/soundfont/extra/kfb-dx-glass-ep.sf3?url";
import kfbDxBellUrl from "../../assets-src/soundfont/extra/kfb-dx-bell.sf3?url";
import kfbDxCrystalUrl from "../../assets-src/soundfont/extra/kfb-dx-crystal.sf3?url";
import kfbDxFmBassUrl from "../../assets-src/soundfont/extra/kfb-dx-fm-bass.sf3?url";
import kfbDxPluckUrl from "../../assets-src/soundfont/extra/kfb-dx-pluck.sf3?url";
import kfbOdinGlassybellUrl from "../../assets-src/soundfont/extra/kfb-odin-glassybell.sf3?url";
import kfbOdinEtherealBellsUrl from "../../assets-src/soundfont/extra/kfb-odin-ethereal-bells.sf3?url";
import kfbOdinSawPluckUrl from "../../assets-src/soundfont/extra/kfb-odin-saw-pluck.sf3?url";
import kfbOdinSynthwavePadUrl from "../../assets-src/soundfont/extra/kfb-odin-synthwave-pad.sf3?url";
import kfbOdinFemaleAahUrl from "../../assets-src/soundfont/extra/kfb-odin-female-aah.sf3?url";
import kfbOdinEdmLeadUrl from "../../assets-src/soundfont/extra/kfb-odin-edm-lead.sf3?url";
import kfbOdinSquareLeadUrl from "../../assets-src/soundfont/extra/kfb-odin-square-lead.sf3?url";
import kfbOdinWobbleBassUrl from "../../assets-src/soundfont/extra/kfb-odin-wobble-bass.sf3?url";
import kfbOdinToyPianoUrl from "../../assets-src/soundfont/extra/kfb-odin-toy-piano.sf3?url";
import kfbVinylFxUrl from "../../assets-src/soundfont/extra/kfb-vinyl-fx.sf3?url";
import kfbHazySinePluckUrl from "../../assets-src/soundfont/extra/kfb-hazy-sine-pluck.sf3?url";
import kfbVelocityFallPadUrl from "../../assets-src/soundfont/extra/kfb-velocity-fall-pad.sf3?url";
import kfbResoNoiseSynthUrl from "../../assets-src/soundfont/extra/kfb-reso-noise.sf3?url";
import kfbResoNoiseHeavyUrl from "../../assets-src/soundfont/extra/kfb-reso-noise-heavy.sf3?url";
import kfbCoreResoUrl from "../../assets-src/soundfont/extra/kfb-core-reso.sf3?url";
import kfbProSupersawUrl from "../../assets-src/soundfont/extra/kfb-pro-supersaw.sf3?url";
import kfbProStabUrl from "../../assets-src/soundfont/extra/kfb-pro-stab.sf3?url";
import kfbProWobbleUrl from "../../assets-src/soundfont/extra/kfb-pro-wobble.sf3?url";
import kfbProVowelChordUrl from "../../assets-src/soundfont/extra/kfb-pro-vowelchord.sf3?url";
import kfbProChipChordUrl from "../../assets-src/soundfont/extra/kfb-pro-chipchord.sf3?url";
import kfbProSawPluckUrl from "../../assets-src/soundfont/extra/kfb-pro-sawpluck.sf3?url";
import kfbProGlassPluckUrl from "../../assets-src/soundfont/extra/kfb-pro-glasspluck.sf3?url";
import kfbProTriPluckUrl from "../../assets-src/soundfont/extra/kfb-pro-tripluck.sf3?url";
import kfbProMalletUrl from "../../assets-src/soundfont/extra/kfb-pro-mallet.sf3?url";
import kfbProCelesteUrl from "../../assets-src/soundfont/extra/kfb-pro-celeste.sf3?url";
import kfbProXyloUrl from "../../assets-src/soundfont/extra/kfb-pro-xylo.sf3?url";
import kfbProEPUrl from "../../assets-src/soundfont/extra/kfb-pro-ep.sf3?url";
import kfbProSawLeadUrl from "../../assets-src/soundfont/extra/kfb-pro-sawlead.sf3?url";
import kfbProSquareLeadUrl from "../../assets-src/soundfont/extra/kfb-pro-squarelead.sf3?url";
import kfbProVoxLeadUrl from "../../assets-src/soundfont/extra/kfb-pro-voxlead.sf3?url";
import kfbProPwmLeadUrl from "../../assets-src/soundfont/extra/kfb-pro-pwmlead.sf3?url";
import kfbProSubUrl from "../../assets-src/soundfont/extra/kfb-pro-sub.sf3?url";
import kfbProGrowlUrl from "../../assets-src/soundfont/extra/kfb-pro-growl.sf3?url";
import kfbProAirPadUrl from "../../assets-src/soundfont/extra/kfb-pro-airpad.sf3?url";
import kfbProSweepUrl from "../../assets-src/soundfont/extra/kfb-pro-sweep.sf3?url";
import kfbLiveLeadUrl from "../../assets-src/soundfont/extra/kfb-live-lead.sf3?url";
import kfbBloomLayerUrl from "../../assets-src/soundfont/extra/kfb-bloom-layer.sf3?url";
import kfbLiveKeysUrl from "../../assets-src/soundfont/extra/kfb-live-keys.sf3?url";
import kfbLivePluckUrl from "../../assets-src/soundfont/extra/kfb-live-pluck.sf3?url";
import kfbLiveBellUrl from "../../assets-src/soundfont/extra/kfb-live-bell.sf3?url";
import kfbLivePadUrl from "../../assets-src/soundfont/extra/kfb-live-pad.sf3?url";
import kfbLiveSuperUrl from "../../assets-src/soundfont/extra/kfb-live-super.sf3?url";
import kfbLiveStabUrl from "../../assets-src/soundfont/extra/kfb-live-stab.sf3?url";
import kfbLiveVoxUrl from "../../assets-src/soundfont/extra/kfb-live-vox.sf3?url";
import kfbLiveSyncUrl from "../../assets-src/soundfont/extra/kfb-live-sync.sf3?url";
import kfbLiveBassUrl from "../../assets-src/soundfont/extra/kfb-live-bass.sf3?url";
import kfbLiveAirUrl from "../../assets-src/soundfont/extra/kfb-live-air.sf3?url";
import kfbKawaiiChordUrl from "../../assets-src/soundfont/extra/kfb-kawaii-chord.sf3?url";
import kfbKawaiiSwellUrl from "../../assets-src/soundfont/extra/kfb-kawaii-swell.sf3?url";
import kfbKawaiiPluckUrl from "../../assets-src/soundfont/extra/kfb-kawaii-pluck.sf3?url";
import kfbKawaiiMusicBoxUrl from "../../assets-src/soundfont/extra/kfb-kawaii-musicbox.sf3?url";
import kfbKawaiiChopUrl from "../../assets-src/soundfont/extra/kfb-kawaii-chop.sf3?url";
import kfbKawaiiLeadUrl from "../../assets-src/soundfont/extra/kfb-kawaii-lead.sf3?url";
import kfbKawaiiSparkleUrl from "../../assets-src/soundfont/extra/kfb-kawaii-sparkle.sf3?url";
import kfbKawaiiSubUrl from "../../assets-src/soundfont/extra/kfb-kawaii-sub.sf3?url";
import kfbKawaiiPadUrl from "../../assets-src/soundfont/extra/kfb-kawaii-pad.sf3?url";
import kfbKawaiiGrowlUrl from "../../assets-src/soundfont/extra/kfb-kawaii-growl.sf3?url";
import kfbKawaiiBendUrl from "../../assets-src/soundfont/extra/kfb-kawaii-bend.sf3?url";
import kfbKawaiiCelestaUrl from "../../assets-src/soundfont/extra/kfb-kawaii-celesta.sf3?url";
import kfbKawaiiToyPianoUrl from "../../assets-src/soundfont/extra/kfb-kawaii-toypiano.sf3?url";
import kfbKawaiiVoxPadUrl from "../../assets-src/soundfont/extra/kfb-kawaii-voxpad.sf3?url";
import kfbKawaiiChopNaUrl from "../../assets-src/soundfont/extra/kfb-kawaii-chopna.sf3?url";
import kfbKawaiiBrightLeadUrl from "../../assets-src/soundfont/extra/kfb-kawaii-brightlead.sf3?url";
import kfbKawaiiBellPadUrl from "../../assets-src/soundfont/extra/kfb-kawaii-bellpad.sf3?url";
import kfbKawaiiStarUrl from "../../assets-src/soundfont/extra/kfb-kawaii-star.sf3?url";
import kfbKawaiiPluckBassUrl from "../../assets-src/soundfont/extra/kfb-kawaii-pluckbass.sf3?url";
import kfbKawaiiHumUrl from "../../assets-src/soundfont/extra/kfb-kawaii-hum.sf3?url";
import kfbStickerFxUrl from "../../assets-src/soundfont/extra/kfb-sticker-fx.sf3?url";
import kfbRainPinFxUrl from "../../assets-src/soundfont/extra/kfb-rain-pin-fx.sf3?url";
import kfbParfaitFxUrl from "../../assets-src/soundfont/extra/kfb-parfait-fx.sf3?url";
import kfbTeacherFxUrl from "../../assets-src/soundfont/extra/kfb-teacher-fx.sf3?url";
import kfbGlassFxUrl from "../../assets-src/soundfont/extra/kfb-glass-fx.sf3?url";
import kfbVillainFxUrl from "../../assets-src/soundfont/extra/kfb-villain-fx.sf3?url";
import kfbRavenFxUrl from "../../assets-src/soundfont/extra/kfb-raven-fx.sf3?url";
import kfbKeyFxUrl from "../../assets-src/soundfont/extra/kfb-key-fx.sf3?url";
import kfbShieldFxUrl from "../../assets-src/soundfont/extra/kfb-shield-fx.sf3?url";
import kfbSlipFxUrl from "../../assets-src/soundfont/extra/kfb-slip-fx.sf3?url";
import kfbGlitterPluckUrl from "../../assets-src/soundfont/extra/kfb-glitter-pluck.sf3?url";
import kfbGlitterChordUrl from "../../assets-src/soundfont/extra/kfb-glitter-chord.sf3?url";
import kfbBoltFxUrl from "../../assets-src/soundfont/extra/kfb-bolt-fx.sf3?url";
import kfbSodaFxUrl from "../../assets-src/soundfont/extra/kfb-soda-fx.sf3?url";
import kfbHardKickUrl from "../../assets-src/soundfont/extra/kfb-hard-kick.sf3?url";
import kfbPunchKickUrl from "../../assets-src/soundfont/extra/kfb-punch-kick.sf3?url";
import kfbTailBassUrl from "../../assets-src/soundfont/extra/kfb-tail-bass.sf3?url";
import kfbHardLeadUrl from "../../assets-src/soundfont/extra/kfb-hard-lead.sf3?url";
import kfbAnthemSawUrl from "../../assets-src/soundfont/extra/kfb-anthem-saw.sf3?url";
import kfbHardFxUrl from "../../assets-src/soundfont/extra/kfb-hard-fx.sf3?url";
import kfbDarkWideUrl from "../../assets-src/soundfont/extra/kfb-dark-wide.sf3?url";
import kfbTriLeadUrl from "../../assets-src/soundfont/extra/kfb-tri-lead.sf3?url";
import kfbPulsePluckUrl from "../../assets-src/soundfont/extra/kfb-pulse-pluck.sf3?url";
import kfbSharpKickUrl from "../../assets-src/soundfont/extra/kfb-sharp-kick.sf3?url";
import kfbNumVoiceAUrl from "../../assets-src/soundfont/extra/kfb-num-voice-a.sf3?url";
import kfbNumVoiceUUrl from "../../assets-src/soundfont/extra/kfb-num-voice-u.sf3?url";
import kfbSawKeysUrl from "../../assets-src/soundfont/extra/kfb-saw-keys.sf3?url";
import kfbPulseGlideUrl from "../../assets-src/soundfont/extra/kfb-pulse-glide.sf3?url";
import kfbTwinSquareUrl from "../../assets-src/soundfont/extra/kfb-twin-square.sf3?url";
import martinGuitarUrl from "../../assets-src/soundfont/extra/martin-acoustic.sf3?url";
import stringsTremoloUrl from "../../assets-src/soundfont/extra/strings-tremolo-vsco.sf3?url";
// 2026-10-25 Surge XT の和音の刻み（人間「和音は全部入れよう」。バンク 1）
import surgeChordPluckCharacterUrl from "../../assets-src/soundfont/extra/surge-chord-pluck-character.sf3?url";
import surgeChordInsideThePlaceUrl from "../../assets-src/soundfont/extra/surge-chord-inside-the-place.sf3?url";
import surgeChordXyloChillUrl from "../../assets-src/soundfont/extra/surge-chord-xylo-chill.sf3?url";
import surgeChordMinorSynthPianoUrl from "../../assets-src/soundfont/extra/surge-chord-minor-synth-piano.sf3?url";
import surgeChord5thElementUrl from "../../assets-src/soundfont/extra/surge-chord-5th-element.sf3?url";
import surgeChordVisitorPlaygroundUrl from "../../assets-src/soundfont/extra/surge-chord-visitor-s-playground.sf3?url";
import surgeChordBellSquare2Url from "../../assets-src/soundfont/extra/surge-chord-bell-square-2.sf3?url";
import surgeChordResetUrl from "../../assets-src/soundfont/extra/surge-chord-reset.sf3?url";
import surgeChordFreeformUrl from "../../assets-src/soundfont/extra/surge-chord-freeform.sf3?url";
import surgeChordHappyOldVibeUrl from "../../assets-src/soundfont/extra/surge-chord-happy-old-vibe.sf3?url";
import surgeChordQuasiUrl from "../../assets-src/soundfont/extra/surge-chord-quasi.sf3?url";
import surgeChordCallUrl from "../../assets-src/soundfont/extra/surge-chord-call.sf3?url";
import surgeChordUnisonMinorityUrl from "../../assets-src/soundfont/extra/surge-chord-unison-minority.sf3?url";
import surgeChordMgUrl from "../../assets-src/soundfont/extra/surge-chord-mg.sf3?url";
import surgeChordEldoradoUrl from "../../assets-src/soundfont/extra/surge-chord-eldorado.sf3?url";
// 2026-10-25 Surge XT の鍵盤（人間が聴いて 9 以外を選んだ。バンク 1）
import surgeKeysDxEpUrl from "../../assets-src/soundfont/extra/surge-keys-dx-ep.sf3?url";
import surgeKeysDxTonezUrl from "../../assets-src/soundfont/extra/surge-keys-dx-tonez.sf3?url";
import surgeKeysNanowave2OscsUrl from "../../assets-src/soundfont/extra/surge-keys-nanowave-2-oscs.sf3?url";
import surgeKeysBellKeys3135Url from "../../assets-src/soundfont/extra/surge-keys-bell-keys-3-1-3-5.sf3?url";
import surgeKeysElectricNightmaresUrl from "../../assets-src/soundfont/extra/surge-keys-electric-nightmares.sf3?url";
import surgeKeysGluckophoneUrl from "../../assets-src/soundfont/extra/surge-keys-gluckophone.sf3?url";
import surgeKeysFmPiano1Url from "../../assets-src/soundfont/extra/surge-keys-fm-piano-1.sf3?url";
import surgeKeysNanowaveWithNimbusUrl from "../../assets-src/soundfont/extra/surge-keys-nanowave-with-nimbus.sf3?url";
import surgeKeysBellPianoUrl from "../../assets-src/soundfont/extra/surge-keys-bell-piano.sf3?url";
import surgeKeysAliasGlassPiano2Url from "../../assets-src/soundfont/extra/surge-keys-alias-glass-piano-2.sf3?url";
import surgeKeysFmEPiano135Url from "../../assets-src/soundfont/extra/surge-keys-fm-e-piano-1-3-5.sf3?url";
import surgeKeysDizzyUrl from "../../assets-src/soundfont/extra/surge-keys-dizzy.sf3?url";
import surgeKeysBellKeys2156Url from "../../assets-src/soundfont/extra/surge-keys-bell-keys-2-1-5-6.sf3?url";
import surgeKeysLightEpUrl from "../../assets-src/soundfont/extra/surge-keys-light-ep.sf3?url";
// 2026-10-25 Surge XT のパッド（人間が聴いて 11 以外を選んだ。バンク 1）
import surgePadHineVertigoUrl from "../../assets-src/soundfont/extra/surge-pad-hine-s-vertigo-110-bpm.sf3?url";
import surgePadNeverendingUrl from "../../assets-src/soundfont/extra/surge-pad-neverending.sf3?url";
import surgePadSparklyUrl from "../../assets-src/soundfont/extra/surge-pad-sparkly.sf3?url";
import surgePadVerbPadUrl from "../../assets-src/soundfont/extra/surge-pad-verb-pad.sf3?url";
import surgePadCrystalsUrl from "../../assets-src/soundfont/extra/surge-pad-crystals.sf3?url";
import surgePadNewtonWasEvilUrl from "../../assets-src/soundfont/extra/surge-pad-newton-was-evil.sf3?url";
import surgePadStringPadUrl from "../../assets-src/soundfont/extra/surge-pad-string-pad.sf3?url";
import surgePadMwPulsatingUrl from "../../assets-src/soundfont/extra/surge-pad-mw-pulsating.sf3?url";
import surgePadBellPadUrl from "../../assets-src/soundfont/extra/surge-pad-bell-pad.sf3?url";
import surgePadBrightUrl from "../../assets-src/soundfont/extra/surge-pad-bright.sf3?url";
import surgePadFifths6Url from "../../assets-src/soundfont/extra/surge-pad-fifths-6.sf3?url";
import surgePadClassicStringsUrl from "../../assets-src/soundfont/extra/surge-pad-classic-strings.sf3?url";
import surgePadBowedUrl from "../../assets-src/soundfont/extra/surge-pad-bowed.sf3?url";
import surgePadPad2MwUrl from "../../assets-src/soundfont/extra/surge-pad-pad-2-mw.sf3?url";
// 2026-10-25 Surge XT のプラック（人間が聴いて 7・8・11・15 以外を選んだ）。番号は 128 以上＝バンク 1（バンク×128＋番号）
import surgePopcornUrl from "../../assets-src/soundfont/extra/surge-pluck-popcorn-pluck.sf3?url";
import surgeBell1Url from "../../assets-src/soundfont/extra/surge-pluck-bell-1.sf3?url";
import surgeGuzhengUrl from "../../assets-src/soundfont/extra/surge-pluck-guzhengish.sf3?url";
import surgeRetroWaveUrl from "../../assets-src/soundfont/extra/surge-pluck-retro-wave.sf3?url";
import surgeConvexUrl from "../../assets-src/soundfont/extra/surge-pluck-convex.sf3?url";
import surgeWoodyUrl from "../../assets-src/soundfont/extra/surge-pluck-woody.sf3?url";
import surgeFantasyBellUrl from "../../assets-src/soundfont/extra/surge-pluck-fantasy-bell.sf3?url";
import surgeNicePluckUrl from "../../assets-src/soundfont/extra/surge-pluck-nice-pluck-1.sf3?url";
import surgeWaveguideUrl from "../../assets-src/soundfont/extra/surge-pluck-simple-waveguide.sf3?url";
import surgeFriendlyUrl from "../../assets-src/soundfont/extra/surge-pluck-friendly.sf3?url";
import surgeMixedFeelingsUrl from "../../assets-src/soundfont/extra/surge-pluck-mixed-feelings.sf3?url";
// import clearPadUrl from "../../assets-src/soundfont/extra/synth-clear-pad.sf3?url";
import seasonFxUrl from "../../assets-src/soundfont/extra/season-fx.sf3?url";
import surgeTropicsUrl from "../../assets-src/soundfont/extra/surge-lead-tropics.sf3?url";
import surgeHappySawsUrl from "../../assets-src/soundfont/extra/surge-lead-happysaws.sf3?url";
import voiceLeadModernUrl from "../../assets-src/soundfont/extra/synth-voice-lead-modern.sf3?url";
import surgeFormantPulseUrl from "../../assets-src/soundfont/extra/surge-lead-formantpulse.sf3?url";
import popKeysUrl from "../../assets-src/soundfont/extra/synth-pop-keys.sf3?url";
// import popStabUrl from "../../assets-src/soundfont/extra/synth-pop-stab.sf3?url";
import popLeadClearUrl from "../../assets-src/soundfont/extra/synth-pop-lead-clear.sf3?url";
import picoLeadUrl from "../../assets-src/soundfont/extra/synth-pico-lead.sf3?url";
import picoLeadRoundUrl from "../../assets-src/soundfont/extra/synth-pico-lead-round.sf3?url";
import pluckGlassUrl from "../../assets-src/soundfont/extra/synth-pluck-glass.sf3?url";
import chip25Url from "../../assets-src/soundfont/extra/synth-chip-pulse25.sf3?url";
import chip12Url from "../../assets-src/soundfont/extra/synth-chip-pulse12.sf3?url";
import reeseUrl from "../../assets-src/soundfont/extra/synth-bass-reese.sf3?url";
import fxElectroUrl from "../../assets-src/soundfont/extra/fx-electro.sf3?url";
import drumsElectroUrl from "../../assets-src/soundfont/extra/drums-electro.sf3?url";
import bassRubnerUrl from "../../assets-src/soundfont/extra/bass-upright-rubner.sf3?url";
import marimbaUrl from "../../assets-src/soundfont/extra/marimba-vcsl.sf3?url";
import xyloUrl from "../../assets-src/soundfont/extra/xylophone-vcsl.sf3?url";
import accordionUrl from "../../assets-src/soundfont/extra/accordion-hohner.sf3?url";
import leadSquareUrl from "../../assets-src/soundfont/extra/synth-lead-square.sf3?url";
import leadSawUrl from "../../assets-src/soundfont/extra/synth-lead-saw.sf3?url";
import leadSuperUrl from "../../assets-src/soundfont/extra/synth-lead-supersaw.sf3?url";
import leadArpUrl from "../../assets-src/soundfont/extra/synth-lead-arp.sf3?url";
import leadCalliopeUrl from "../../assets-src/soundfont/extra/synth-lead-calliope.sf3?url";
import leadFifthsUrl from "../../assets-src/soundfont/extra/synth-lead-fifths.sf3?url";
import leadBassUrl from "../../assets-src/soundfont/extra/synth-lead-bass.sf3?url";
import polyAnalogUrl from "../../assets-src/soundfont/extra/synth-poly-analog.sf3?url";
import stringsMachineUrl from "../../assets-src/soundfont/extra/synth-strings-machine.sf3?url";
import synthStrings1Url from "../../assets-src/soundfont/extra/synth-strings-1.sf3?url";
import synthStrings2Url from "../../assets-src/soundfont/extra/synth-strings-2.sf3?url";
import brassAnalogUrl from "../../assets-src/soundfont/extra/synth-brass-analog.sf3?url";
import brassZynUrl from "../../assets-src/soundfont/extra/synth-brass-zyn.sf3?url";
import brassDx7Url from "../../assets-src/soundfont/extra/synth-brass-dx7.sf3?url";
import bassMoogUrl from "../../assets-src/soundfont/extra/synth-bass-moog.sf3?url";
import bassZynUrl from "../../assets-src/soundfont/extra/synth-bass-zyn.sf3?url";
import bassLatelyUrl from "../../assets-src/soundfont/extra/synth-bass-lately.sf3?url";
import bassAcidUrl from "../../assets-src/soundfont/extra/synth-bass-acid.sf3?url";
import bassDx7Url from "../../assets-src/soundfont/extra/synth-bass-dx7.sf3?url";
import processorUrl from "spessasynth_lib/dist/spessasynth_processor.min.js?url";
import { AudioEngine } from "../../src/audio/audio-engine";
import { registerCabIr } from "../../src/audio/fx-extra";
import { CAB_IRS } from "./cab-irs";
// 録音のキャビネットIRを登録する（fx の cabir に "ir": "dfc-ampmix" などと書くと使える。ゲーム本体には入れない）
for (const ir of CAB_IRS) {
  const bin = atob(ir.b64);
  const bytes = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
  registerCabIr(ir.name, new Float32Array(bytes.buffer), ir.rate);
}
import { allEntries, getTrack, STYLE_LABEL } from "../../src/audio/catalog";
import "../../src/audio/user-songs";
import "../../src/audio/archive-songs";
import { BLANK_TEMPLATES, createBlankScore, type BlankTemplate } from "../../src/audio/blank-song";
import { midiToScore } from "../../src/audio/midi-import";
import { scoreToCsv, scoreToMusicXml } from "../../src/audio/musicxml";
import { encodeFlac } from "../../src/audio/flac";
import { muxOggOpus, type OpusPacket } from "../../src/audio/ogg-opus";
import { barBeats, DENOMINATORS, timeSignatureOf, unitBeats } from "../../src/audio/time-signature";
import { hasCode, validateAmpPlugin, type AmpPluginDef } from "../../src/audio/amp-plugins";
import { midiToName } from "../../src/audio/compose";
import { CHORD_SHAPES, chordIntervals } from "../../src/audio/chord-input";
import { addNotes, copyNotes, moveNotes, quantizeNotes, notesInRange, notesToEvents, noteStartAt, pasteNotes, removeNotes, resizeNote, setNotesLength, trackToNotes, trackTotalBeats, type RollNote } from "../../src/audio/edit";
import { composeFinale, FINALES } from "../../src/audio/finale";
import { GM_PROGRAM } from "../../src/audio/gm-map";
import { scoreToMidi, scoreToMidiInfo, setHihatHalfKey, volumeCeiling } from "../../src/audio/midi-export";
import { storeZip } from "./zip";
import { PRO_CATS, PRO_SOUNDS, PRO_URL, applyPro, proCredits, proDemo, proOfProgram, type ProSound } from "./pro-sounds";
import { groupGainDb, mixGroupsOf, mixRulesChange, setGroupGainDb, trackNumbersLabel, type MixGroup } from "../../src/audio/mix-groups";
import { analyzeChannels, type Analysis } from "../../src/audio/auto-mix";
import { AMP_PRESETS, AMP_PRESET_NAMES, type AmpPresetName } from "../../src/audio/amp";
import { NamHost } from "../../src/audio/nam/nam-host";
import { FX_INFO, FX_TYPES } from "../../src/audio/fx-chain";
import { FX_KNOBS, FX_MIX_KNOB, PAN_SCALE, TRACK_KNOBS, volumeScale, type KnobSpec } from "../../src/audio/fx-knobs";
import { formatKnobValue, knobToValue, valueToKnob, type KnobScale } from "../../src/audio/knob-scale";
import { createKnob, type KnobHandle } from "./knob";
import { AI_SONG_GUIDE, AI_SONG_SCHEMA, aiSongToScore } from "../../src/audio/ai-song";
import { buildNewSong, type NewSongFeel } from "../../src/audio/newsong";
import { noteNameToMidi } from "../../src/audio/note";
import { ps2Edition } from "../../src/audio/ps2-edition";
import { realEdition } from "../../src/audio/real-edition";
import { getScoreDurationSec, REST, type AmpSetting, type Instrument, type Score, type Track } from "../../src/audio/score";
import { composeSong, type Style } from "../../src/audio/songwriter";
import { encodeWav, type WavBits } from "../../src/audio/wav";
import { bytesToBase64, type AudioTrack } from "../../src/audio/audio-clips";
import { ClipPlayer, listInputs, openInput, startRecording, type InputMode, type LiveInput, type Recording } from "./audio-rec";
import { normalizePeak, renderScoreOffline } from "../../src/audio/offline-render";
import { normalizeLoudness } from "../../src/audio/loudness";

// 1ファイルのHTMLでは外部ファイルを読み込めないので、埋め込んだ素材（データURL）を録音音源の再生に渡す
/** ページ版（build.mjs --web）: 音源は別のファイル。使う時に、その場で読む（番号 → ファイル名は index.html の __assetFiles） */
declare global {
  // eslint-disable-next-line no-var
  var __assetFiles: Record<string, string> | undefined;
}
function fetchAsset(key: string): Uint8Array {
  const file = globalThis.__assetFiles?.[key];
  if (!file) throw new Error(`この版には、その音源が入っていません（${key}）`);
  const x = new XMLHttpRequest();
  x.open("GET", file, false);
  x.overrideMimeType("text/plain; charset=x-user-defined");
  x.send(null);
  if (x.status !== 200 && x.status !== 0) throw new Error(`音源を読めませんでした: ${file}（${x.status}）`);
  const s = x.responseText;
  const out = new Uint8Array(s.length);
  for (let i = 0; i < s.length; i++) out[i] = s.charCodeAt(i) & 255;
  return out;
}
/** この版に、その音源のファイルが入っているか（ページ版は、置き場の上限のため、前からある音源の一部だけを入れている。1ファイル版は、いつも全部入っている） */
function hasAsset(url: string | null | undefined): boolean {
  const files = globalThis.__assetFiles;
  if (!url || !files || !url.startsWith("asset:")) return true;
  const hash = url.lastIndexOf("#p");
  return (hash > 0 ? url.slice(6, hash) : url.slice(6)) in files;
}
/** 音源を選ぶ一覧（この版に入っているものだけ） */
const fontOptions = (table: Record<string, { label: string; url: string | null }>): [string, string][] => Object.entries(table).filter(([, v]) => hasAsset(v.url)).map(([id, v]) => [id, v.label]);
function bytesOf(dataUrl: string): Uint8Array {
  // 「…#p30」のように後ろに番号がついていたら、音源の楽器の番号を書きかえて返す（同じ録音を別の番号で使うとき、埋め込みを1つで済ませる）
  const hash = dataUrl.lastIndexOf("#p");
  const remap = hash > 0 ? Number(dataUrl.slice(hash + 2)) : null;
  const body = hash > 0 ? dataUrl.slice(0, hash) : dataUrl;
  // "asset:キー" は HTML の <script type="text/plain" id="asset-キー"> に置いた base64（build.mjs）。ページ版では、別のファイル
  if (body.startsWith("asset:") && !document.getElementById("asset-" + body.slice(6))) { const f = fetchAsset(body.slice(6)); return remap === null ? f : reprogram(f, remap); }
  const b64 = body.startsWith("asset:") ? (document.getElementById("asset-" + body.slice(6))?.textContent ?? "") : body.slice(body.indexOf(",") + 1);
  const bin = atob(b64);
  const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
  return remap === null ? out : reprogram(out, remap);
}
/** SF2/SF3 の楽器の見出し（phdr）の番号を書きかえる（128 以上は バンク×128＋番号）。2026-10-25 埋め込みが V8 の文字列の上限を超えたので、同じ録音の重複をなくすため */
function reprogram(buf: Uint8Array, program: number): Uint8Array {
  const dv = new DataView(buf.buffer, buf.byteOffset, buf.byteLength);
  const tag = (o: number): string => String.fromCharCode(buf[o], buf[o + 1], buf[o + 2], buf[o + 3]);
  const walk = (start: number, end: number): boolean => {
    let o = start;
    while (o + 8 <= end) {
      const id = tag(o); const size = dv.getUint32(o + 4, true);
      if (id === "LIST") { if (walk(o + 12, o + 8 + size)) return true; }
      else if (id === "phdr") {
        for (let r = o + 8; r + 38 <= o + 8 + size - 38; r += 38) { dv.setUint16(r + 20, program & 127, true); dv.setUint16(r + 22, program >> 7, true); }
        return true;
      }
      o += 8 + size + (size & 1);
    }
    return false;
  };
  walk(12, buf.byteLength);
  return buf;
}
// 録音音源の切りかえ（作曲ソフトのサウンド欄）。game＝ゲームと同じ音源（FluidR3）、gu＝GeneralUser GS
type SoundfontId = "game" | "gu";
const SOUNDFONTS: Record<SoundfontId, { label: string; url: string }> = {
  game: { label: "ゲームと同じ（FluidR3）", url: soundfontUrl },
  gu: { label: "GeneralUser GS（作曲ソフトだけ）", url: generalUserUrl },
};
// ベース・ドラムの音源の切りかえ（"std"＝選んだ録音音源そのまま）
const BASS_FONTS: Record<string, { label: string; url: string | null }> = {
  std: { label: "標準（上の音源）", url: null },
  finger: { label: "エレキベース 指弾き（FreePats）", url: bassFingerUrl },
  pick: { label: "エレキベース ピック（FreePats）", url: bassPickUrl },
  rock: { label: "ロックベース", url: bassRockUrl },
  metal: { label: "メタルベース", url: bassMetalUrl },
  jazz: { label: "ジャズベース", url: bassJazzUrl },
  jpop: { label: "J-POPベース", url: bassJpopUrl },
  growly: { label: "Growly Bass（Jazz Bass の指弾き。Karoryfer。CC0）", url: bassGrowlyUrl },
  // 2026-10-20 ケルト曲のウッドベース: エレキの jazz では楽器ごとの点数が 6.6 と低く出だしが硬いので、本物のコントラバスのピチカート（VSCO 2 CE。CC0）を
  upright: { label: "ウッドベース（コントラバスのピチカート。VSCO 2 CE。CC0）", url: bassUprightUrl },
  // 2026-10-20 ジャズのウッドベース: 1958年のコントラバスの指弾き（D. Smolken。CC0）。弦の鳴りが太く、ジャズのウォーキング向き
  rubner: { label: "ジャズのウッドベース（1958年のコントラバスの指弾き。D. Smolken。CC0）", url: bassRubnerUrl },
  // 2026-10-22 Black And Blue Basses（Karoryfer。CC0）の5弦ベースの指弾き・ライン録音。強さ4層×録音2つ、低い B0 まで。
  //   GM 37（パートの patch "bassMute"）に、ゴーストノート（強さ 1〜100。「,」「,,」の音）とスタッカート（101〜127。ふつうの音）の録音
  bnb: { label: "5弦ベース 指弾き（Black And Blue Basses。強さ4層・B0 まで。CC0）", url: bassBnbUrl },
  // ラウド向け: 同じ録音を明るくゴリッと（250Hz を引き、900Hz・2.5kHz を持ち上げ）。歪みはアンプで
  "bnb-loud": { label: "5弦ベース 指弾き・ラウド向けに明るく（Black And Blue Basses。CC0）", url: bassBnbLoudUrl },
};
const DRUM_FONTS: Record<string, { label: string; url: string | null }> = {
  std: { label: "標準（上の音源）", url: null },
  muldjord: { label: "生ドラム Muldjord Kit", url: drumsMuldjordUrl },
  // 2026-10-20 電子ドラム（テクノポップ・ダンス・ボカロ）: FreePats Synthesizer Percussion（CC0）＋このソフトで合成したダンス向けの締まったキック（36）
  electro: { label: "電子ドラム（アナログのドラムマシン風。CC0）", url: drumsElectroUrl },
  rock: { label: "ロックドラム", url: drumsRockUrl },
  metal: { label: "メタルドラム", url: drumsMetalUrl },
  jazz: { label: "ジャズドラム", url: drumsJazzUrl },
  jpop: { label: "J-POPドラム", url: drumsJpopUrl },
  supra: { label: "スープラ（乾いた金属スネア）", url: drumsSupraUrl },
  "rock-aux": { label: "ロックドラム＋録音の小物（シェイカー・タンバリンなど）", url: drumsRockAuxUrl },
  "muldjord-aux": { label: "Muldjord＋録音の小物", url: drumsMuldjordAuxUrl },
  "jpop-aux": { label: "J-POPドラム＋録音の小物", url: drumsJpopAuxUrl },
  "metal-aux": { label: "メタルドラム＋録音の小物", url: drumsMetalAuxUrl },
  "jazz-aux": { label: "ジャズドラム＋録音の小物", url: drumsJazzAuxUrl },
  "supra-aux": { label: "スープラ＋録音の小物", url: drumsSupraAuxUrl },
  // 2026-10-22 CrocellKit（DrumGizmo。メタルのアルバム録音のキット。CC BY 4.0・クレジット必要）: チャイナ2枚・スプラッシュ2枚・クラッシュ3枚＋止め打ち・ライドのベル。
  //   crash パートの音名: B3＝チャイナ2・A3＝スプラッシュ2・C3＝クラッシュ3・C#2／G#2＝クラッシュ1／2の止め打ち（docs/sound/drum-keys-crocell.md）
  crocell: { label: "生ドラム CrocellKit（メタル向け。チャイナ2・スプラッシュ2・クラッシュ3＋止め打ち）", url: drumsCrocellUrl },
  "crocell-punch": { label: "生ドラム CrocellKit（乾いてパンチ。部屋の鳴りなし・太鼓ごとに音作り済み）", url: drumsCrocellPunchUrl },
  "crocell-punch-heavy": { label: "生ドラム CrocellKit（乾いてパンチ・キックのカチッを控えて胴の重さを足した版）", url: drumsCrocellPunchHeavyUrl },
  "crocell-warm": { label: "生ドラム CrocellKit（丸く長いキックと、胴の太いスネア。参考の録音7に合わせた版）", url: drumsCrocellWarmUrl },
  "crocell-aux": { label: "CrocellKit＋録音の小物", url: drumsCrocellAuxUrl },
  // 2026-10-22 Naked Drums（Wilkinson Audio。SFZ 化 kinwie。CC BY 4.0・クレジット必要）＋Frankensnare（Karoryfer。CC0）のスネア。鍵盤は docs/sound/drum-keys-naked.md
  naked: { label: "生ドラム Naked Drums（素直な混ぜ方。タム5つ・チャイナ2・スプラッシュ2＋止め打ち）", url: drumsNakedUrl },
  "naked-punch": { label: "生ドラム Naked Drums（乾いてパンチ。部屋は潰して少し・太鼓ごとに音作り済み）", url: drumsNakedPunchUrl },
  "naked-punch-fs": { label: "Naked Drums（乾いてパンチ）＋スネアを Frankensnare の 14x8 アルミに（強さ 118 以上でリムショット）", url: drumsNakedPunchFsUrl },
  "naked-punch-stack": { label: "Naked Drums（乾いてパンチ）＋スネアに Frankensnare の 14x8 アルミを重ねる", url: drumsNakedPunchStackUrl },
};
// 2026-12-30 プロ音源（見本帳の番号つき）のドラム: 「ドラム音源」の中からも選べる
for (const p of PRO_SOUNDS) if (p.program === null && PRO_URL[p.no]) DRUM_FONTS[`pro-${p.no}`] = { label: `プロ音源 ${p.no}　${p.name}`, url: PRO_URL[p.no] };
// ギター（ジャズギター26・クリーンギター27）の音源。Karoryfer Samples「Black And Green Guitars」（CC0）の録音
const GUITAR_FONTS: Record<string, { label: string; url: string | null }> = {
  std: { label: "標準（上の音源）", url: null },
  gretsch: { label: "Gretsch（明るいクリーン）", url: guitarGretschUrl },
  hofner: { label: "Hofner（丸い音）", url: guitarHofnerUrl },
  "fsbs-direct": { label: "FSBS 直接録音（アンプに通す前提。CC0）", url: guitarFsbsDirectUrl },
  "fsbs-clean": { label: "FSBS クリーン（アンプ・エフェクト入りの録音。CC0）", url: guitarFsbsCleanUrl },
  "fsbs-jazz": { label: "FSBS ジャズ（CC0）", url: guitarFsbsJazzUrl },
  emily: { label: "Emily（直接録音。ハムバッカー系で太い。CC0）", url: guitarEmilyUrl },
  shiny: { label: "Shiny（アーチトップのピックアップ録音。4層×ラウンドロビン。CC0）", url: guitarShinyUrl },
  "shiny-acoustic": { label: "Shiny アコースティック（アーチトップをマイクで録った鉄弦の生音。アコギ代わり。CC0）", url: guitarShinyAcousticUrl },
  nylon: { label: "ナイロンギター（スパニッシュ。CC0）", url: guitarNylonUrl },
  pluck: { label: "弦モデル（やわらかく温かい。標準の弦モデル）", url: guitarPluckWarmUrl },
  "pluck-mellow": { label: "弦モデル（さらにまろやか）", url: guitarPluckMellowUrl },
  "pluck-deep": { label: "弦モデル（重く低音寄り）", url: guitarPluckDeepUrl },
  "pluck-deepair": { label: "弦モデル（重く低音寄り＋弾き始めの抜け）", url: guitarPluckDeepAirUrl },
  "pluck-soft": { label: "弦モデル（少しやわらかい。保存版）", url: guitarPluckSoftUrl },
  "pluck-clear": { label: "弦モデル（クリア。空気感が強い）", url: guitarPluckClearUrl },
};
// オーケストラ（弦・金管・木管・ティンパニ・ハープ・マリンバ・オルガン）の音源。VSCO 2 Community Edition（CC0）の録音
const ORCH_FONTS: Record<string, { label: string; url: string | null }> = {
  std: { label: "標準（上の音源）", url: null },
  vsco: { label: "オーケストラ（VSCO 2 CE。弦・金管・木管・ティンパニ・ハープ）", url: orchestraUrl },
};
// グランドピアノ。Salamander Grand Piano V3（Alexander Holm。CC BY 3.0）の録音
const PIANO_FONTS: Record<string, { label: string; url: string | null }> = {
  std: { label: "標準（上の音源）", url: null },
  salamander: { label: "グランドピアノ（Salamander）", url: pianoSalamanderUrl },
  upright: { label: "アップライトピアノ（Karoryfer。CC0）", url: pianoUprightUrl },
  "upright-bright": { label: "アップライトピアノ 明るめ（CC0）", url: pianoUprightBrightUrl },
  // 鍵盤・オルガン・パッド（GM の番号を差し替える。曲の keys はエレピ=4、organ=16〜19、pad=88〜95）
  cp80: { label: "エレピ CP80（Greg Sullivan。CC BY 3.0・クレジット必須）", url: epianoCp80Url },
  wurlitzer: { label: "エレピ Wurlitzer EP200（Greg Sullivan。CC BY 3.0・クレジット必須）", url: epianoWurlitzerUrl },
  pianet: { label: "エレピ Pianet T（Greg Sullivan。CC BY 3.0・クレジット必須）", url: epianoPianetUrl },
  "organ-drawbar": { label: "オルガン ドローバー（16）", url: organDrawbarUrl },
  "organ-perc": { label: "オルガン パーカッシブ（17）", url: organPercUrl },
  "organ-rock": { label: "オルガン ロック（18）", url: organRockUrl },
  "organ-church": { label: "パイプオルガン（19）", url: organChurchUrl },
  "pad-newage": { label: "パッド ニューエイジ（88）", url: padNewageUrl },
  "pad-choir": { label: "パッド コーラス（91）", url: padChoirUrl },
  "pad-bowed": { label: "パッド ボウド（92）", url: padBowedUrl },
  "pad-sweep": { label: "パッド スウィープ（95）", url: padSweepUrl },
  // 鍵盤・シンセの追加（GM の番号を差し替える。末尾の（）が GM の番号。オーケストラ音源を選ぶと 9・12 などはそちらが優先される）
  "piano-ydp": { label: "グランドピアノ YDP（Disklavier Pro。CC BY 3.0・クレジット必須）（0）", url: pianoYdpUrl },
  "honkytonk": { label: "ホンキートンクピアノ（古いピアノの録音。CC0）（3）", url: pianoHonkyUrl },
  "epiano-fm": { label: "エレピ FM（DX7 風。CC0）（4）", url: epianoFmUrl },
  "epiano-fm-bright": { label: "エレピ FM 明るめ（CC0）（4）", url: epianoFmBrightUrl },
  "epiano-tx81z": { label: "エレピ FM（TX81Z 実機の録音。CC0）（4）", url: epianoTx81zUrl },
  "epiano-tx81z-piano": { label: "ピアノ風 FM（TX81Z Piano 1。CC0）（4）", url: epianoTx81zPianoUrl },
  "clavi-fm": { label: "クラビ風 FM（TX81Z Clavisynth。本物のクラビネットではない。CC0）（7）", url: clavFmUrl },
  "harpsi-french": { label: "チェンバロ フランス型（VCSL。CC0）（6）", url: harpsFrenchUrl },
  "harpsi-italian": { label: "チェンバロ イタリア型（VCSL。CC0）（6）", url: harpsItalianUrl },
  "chimes": { label: "ハンドチャイム（セレスタ代わり。VCSL。CC0）（8）", url: chimesUrl },
  "glass": { label: "水のグラス（やわらかい鐘。セレスタ代わり。CC0）（8）", url: glassUrl },
  "glock": { label: "グロッケン（VCSL。CC0）（9）", url: glockUrl },
  "vibes": { label: "ビブラフォン（VCSL。CC0）（11）", url: vibesUrl },
  "marimba": { label: "マリンバ（VCSL。CC0）（12）", url: marimbaUrl },
  "xylophone": { label: "シロフォン（VCSL。CC0）（13）", url: xyloUrl },
  "accordion": { label: "アコーディオン（Hohner。FreePats。CC0）（21）", url: accordionUrl },
  "lead-square": { label: "シンセリード スクエア（CC0）（80）", url: leadSquareUrl },
  "lead-saw": { label: "シンセリード ソー（自作の合成。CC0 扱い）（81）", url: leadSawUrl },
  "lead-supersaw": { label: "シンセリード スーパーソー（自作の合成）（81）", url: leadSuperUrl },
  "lead-arp": { label: "シンセ アルペジオ向けの短い音（自作の合成）（81）", url: leadArpUrl },
  "lead-calliope": { label: "シンセリード カリオペ（CC0）（82）", url: leadCalliopeUrl },
  "lead-fifths": { label: "シンセリード 5度（CC0）（86）", url: leadFifthsUrl },
  "lead-bass": { label: "シンセリード ベース＋リード（CC0）（87）", url: leadBassUrl },
  "poly-analog": { label: "ポリシンセ ジュピター系（自作の合成）（90）", url: polyAnalogUrl },
  "strings-machine": { label: "ストリングスマシン（自作の合成）（50）", url: stringsMachineUrl },
  "strings-1": { label: "シンセストリングス 1（CC0）（50）", url: synthStrings1Url },
  "strings-2": { label: "シンセストリングス 2（CC0）（51）", url: synthStrings2Url },
  "brass-analog": { label: "シンセブラス アナログ（自作の合成）（62）", url: brassAnalogUrl },
  "brass-zyn": { label: "シンセブラス 1（CC0）（62）", url: brassZynUrl },
  "brass-dx7": { label: "シンセブラス DX7 風（CC0）（63）", url: brassDx7Url },
  "bass-moog": { label: "シンセベース ムーグ系（自作の合成）（38）", url: bassMoogUrl },
  "bass-zyn": { label: "シンセベース 1（CC0）（38）", url: bassZynUrl },
  "bass-lately": { label: "シンセベース Lately Bass（TX81Z 風。CC0）（38）", url: bassLatelyUrl },
  "bass-acid": { label: "シンセベース アシッド（自作の合成）（39）", url: bassAcidUrl },
  "bass-dx7": { label: "シンセベース DX7 風（CC0）（39）", url: bassDx7Url },
};
let orchId = "std";
let pianoId = "std";
let guitarId = "std";
let bassId = "std";
let drumsId = "std";
let soundfontId: SoundfontId = "game";
try {
  const saved = window.localStorage.getItem("sunshine-composer-soundfont");
  if (saved === "gu" && hasAsset(generalUserUrl)) soundfontId = "gu";
  const b = window.localStorage.getItem("sunshine-composer-bass");
  if (b && b in BASS_FONTS && hasAsset(BASS_FONTS[b].url)) bassId = b;
  const g = window.localStorage.getItem("sunshine-composer-guitar");
  if (g && g in GUITAR_FONTS && hasAsset(GUITAR_FONTS[g].url)) guitarId = g;
  const d = window.localStorage.getItem("sunshine-composer-drums");
  if (d && d in DRUM_FONTS && hasAsset(DRUM_FONTS[d].url)) drumsId = d;
  const o = window.localStorage.getItem("sunshine-composer-orchestra");
  if (o && o in ORCH_FONTS && hasAsset(ORCH_FONTS[o].url)) orchId = o;
  const pn = window.localStorage.getItem("sunshine-composer-piano");
  if (pn && pn in PIANO_FONTS && hasAsset(PIANO_FONTS[pn].url)) pianoId = pn;
} catch { /* 保存を読めなくても、既定で始める */ }
async function applySoundfont(id: SoundfontId): Promise<void> {
  soundfontId = id;
  soundfontCopy = bytesOf(SOUNDFONTS[id].url).buffer as ArrayBuffer;
  await engine.swapSoundfont(soundfontCopy.slice(0));
  try { window.localStorage.setItem("sunshine-composer-soundfont", id); } catch { /* 保存できなくてもよい */ }
}
let soundfontCopy: ArrayBuffer | null = null;
try {
  // 再生エンジンは読み込み時にデータを使い切るので、WAVの書き出し用に控えを別に持つ
  soundfontCopy = bytesOf(soundfontId === "gu" ? generalUserUrl : soundfontUrl).buffer as ArrayBuffer;
  globalThis.__sampledAssets = { soundfont: soundfontCopy.slice(0), processorUrl };
} catch (error) {
  console.warn("録音音源の埋め込みを読めませんでした:", error);
}
type OverlaySlot = "bass" | "drums" | "guitar" | "orchestra" | "piano";
async function applyOverlay(slot: OverlaySlot, id: string): Promise<void> {
  const table = slot === "bass" ? BASS_FONTS : slot === "guitar" ? GUITAR_FONTS : slot === "orchestra" ? ORCH_FONTS : slot === "piano" ? PIANO_FONTS : DRUM_FONTS;
  if (slot === "bass") bassId = id; else if (slot === "guitar") guitarId = id; else if (slot === "orchestra") orchId = id; else if (slot === "piano") pianoId = id; else drumsId = id;
  // 半開きのハイハット（グリッドの h）: 鍵盤 95 に半開きの録音がある音源（CrocellKit・Naked Drums）は 95、ほかはオープン（46）
  if (slot === "drums") setHihatHalfKey(/^(crocell|naked|pro-)/.test(id) ? 95 : 46);
  const url = table[id]?.url;
  await engine.setOverlaySoundfont(slot, url && hasAsset(url) ? tryBytes(url) : null);
  try { window.localStorage.setItem(`sunshine-composer-${slot}`, id); } catch { /* 保存できなくてもよい */ }
}
/**
 * 木琴・鉄琴・アコーディオン（2026-10-16、人間の指示「木琴、鉄琴、アコーディオンも音源追加して」）。
 * 曲がその楽器（instrument: xylophone・glockenspiel・accordion。木琴とアコーディオンは patch でも）を使っているときだけ、録音音源を重ねる。
 * 使っていない曲の音は変わらない（鐘 bell の GM 9 は、これまでどおり）。ピアノの音源の選択とも別なので、ピアノと一緒に鳴らせる。
 */
const EXTRA_FONTS: Record<string, { programs: number[]; url: string }> = {
  xylophone: { programs: [13], url: xyloUrl }, glockenspiel: { programs: [], url: glockUrl }, accordion: { programs: [21], url: accordionUrl },
  // 2026-10-19 人間「電子音は使わず、実際の楽器の音を」: ビブラフォン（VCSL）・テナーサックス（VCSL）・カリンバ（VCSL Tanzania）の録音を、使う曲だけ重ねる
  vibes: { programs: [11], url: vibesUrl }, tenorSax: { programs: [66], url: saxTenorUrl }, kalimba: { programs: [108], url: kalimbaVcslUrl },
  // 2026-10-19 人間「作曲ソフトの音源にカホンを追加して」: VCSL Cajon（CC0）。低音・トーン・スラップ × 強さ3層 × 2回ずつの録音
  cajon: { programs: [115], url: cajonUrl },
  // 2026-10-20 ラウドロック: 歪みギター（GM 30）を「歪ませる前の録音（DI）」で鳴らす（曲の diGuitar で選んだときだけ。アンプ側で歪ませる）。
  //   今までの GM 30 は歪んだ録音で、さらにアンプで歪ませる二重の歪みになり、耳に痛く割れて聞こえていた
  "di-emily": { programs: [], url: diEmilyUrl }, "di-fsbs": { programs: [], url: diFsbsUrl },
  // リードギター（GM 29。歪んだ録音）も同じく DI に（leadGuitar のアンプで歪ませる）
  "di-emily-29": { programs: [], url: diEmily29Url }, "di-fsbs-29": { programs: [], url: diFsbs29Url },
  // 実楽器版（real-edition）は歪みギターを GM 27（クリーン＝アンプに通す前の音）で鳴らすので、GM 27 も DI の録音にする。
  //   これが無いと、標準の音源のクリーンギター（短いループの録音）をハイゲインに通すことになり、ループの周期で揺れて聞こえていた（2026-10-20）
  "di-emily-27": { programs: [], url: guitarEmilyUrl }, "di-fsbs-27": { programs: [], url: guitarFsbsDirectUrl },
  // 2026-10-21 パートごとのギターの録音（パートの di。使われていない GM の番号に置き、使うパートだけ program をその番号にする）
  //   112＝Emily（ハムバッカー・太い）・113＝FSBS（シングルコイル・明るい）・114＝Shiny（アーチトップ）・31＝Gretsch（明るいホロウ）・23＝Hofner（丸いホロウ）
  "part-di-emily": { programs: [112], url: partDiEmilyUrl }, "part-di-fsbs": { programs: [113], url: partDiFsbsUrl }, "part-di-shiny": { programs: [114], url: partDiShinyUrl },
  "part-di-gretsch": { programs: [31], url: partDiGretschUrl }, "part-di-hofner": { programs: [23], url: partDiHofnerUrl },
  // 弦の雑音（Emilyguitar の noises・release。CC0）。C2＝指がすべる・C#2〜F2＝ミュートした弦（5種）・F#2＝ピックが弦に触れる・G2＝弦を止める
  guitarNoise: { programs: [2], url: guitarNoiseUrl },
  // 2026-10-22 ギターの飾り（EG-IPT の DI 録音。CC BY 4.0）: 15＝ピックスクレイプ・弦こすり・手でたたく・ナチュラルハーモニクス、22＝全音スライド上、64＝全音スライド下
  guitarFx: { programs: [15, 22, 64], url: guitarFxEgiptUrl },
  // 2026-10-22 本物のシンバルの効果音（逆再生・スウェル・長い一打。CrocellKit とオスロ大学の録音。CC BY 4.0）。合成のライザー（fxElectro）の代わりに
  cymbalFx: { programs: [127], url: fxCymbalRealUrl },
  // 2026-10-20 ジャンル別の追加音源（使う曲だけ重ねる。使っていない曲の音は変わらない）
  // ジャズ: アルトサックス（Karoryfer Weresax）・バリトンサックス（Karoryfer Bear Sax）・ハーマンミュートのトランペット（VSCO 2 CE）
  altoSax: { programs: [65], url: saxAltoUrl }, bariSax: { programs: [67], url: saxBariUrl }, mutedTrumpet: { programs: [59], url: trumpetHarmonUrl },
  // ケルト: フォークハープ（VCSL）・ソプラノリコーダー（VCSL。ティンホイッスルの代わり）・枠太鼓（VCSL。バウロンの代わり）・バグパイプの本物の録音（FreePats 2026）
  folkHarp: { programs: [111], url: harpFolkUrl }, tinWhistle: { programs: [78], url: whistleRecUrl }, frameDrum: { programs: [116], url: frameDrumUrl }, bagpipe: { programs: [109], url: bagpipeRealUrl },
  // 電子音楽・テクノポップ・ダンス・ボカロ: プラック・チップチューンのパルス波 25%／12.5%・リースベース・効果音（ライザーなど）。すべてこのソフトで合成したもの
  // 2026-10-21 現代的な空間のシンセ（自作の合成。空き番号 122・123）
  supersawPad: { programs: [122], url: superAirUrl }, glassPluck: { programs: [123], url: pluckGlassUrl },
  // 2026-10-25 現代的なシンセ（自作の合成。ステレオ。GM の空き番号 1・5・10・23・31・44・69・74・76・112）
  modernLead: { programs: [1], url: modernLeadUrl }, modernSupersaw: { programs: [5], url: modernSupersawUrl }, fbChord: { programs: [10], url: fbChordUrl }, modernPluck: { programs: [23], url: modernPluckUrl }, popBell: { programs: [31], url: popBellUrl }, modernBass: { programs: [44], url: modernBassUrl }, vocalChop: { programs: [69], url: vocalChopUrl }, modernPad: { programs: [74], url: modernPadUrl }, kawaiiArp: { programs: [76], url: kawaiiArpUrl }, brightLead: { programs: [112], url: brightLeadUrl },
  // 2026-10-25 クリアで揺れの少ないシンセ（113・114）と、季節を感じる音・小さな打楽器（105。鍵盤ごとに別の音）
  surgeDnaSeq: { programs: [113], url: surgeDnaSeqUrl }, surgeResofest: { programs: [114], url: surgeResofestUrl }, seasonFx: { programs: [105], url: seasonFxUrl },
  // 2026-10-25 声のように聞こえるリード（ボカロらしい歌の役。声ではなくシンセ。母音「あ」54・「う」91）
  // 2026-10-25 自作の声リード（あ・う）とポップリード・クリアリードは使っていなかったので、番号を Surge XT のリードに渡した
  surgeTropics: { programs: [54], url: surgeTropicsUrl }, surgeHappySaws: { programs: [91], url: surgeHappySawsUrl }, voiceLeadModern: { programs: [92], url: voiceLeadModernUrl },
  // 2026-10-25 ポップな音（自作の合成）
  surgeFormantPulse: { programs: [93], url: surgeFormantPulseUrl }, popKeys: { programs: [94], url: popKeysUrl }, surgeParaphonic: { programs: [95], url: surgeParaphonicUrl }, popLeadClear: { programs: [96], url: popLeadClearUrl }, picoLead: { programs: [97], url: picoLeadUrl }, picoLeadRound: { programs: [98], url: picoLeadRoundUrl },
  // 2026-10-25 Surge XT のパッド（バンク 1）
  surgePadHineVertigo: { programs: [139], url: surgePadHineVertigoUrl }, surgePadNeverending: { programs: [140], url: surgePadNeverendingUrl }, surgePadSparkly: { programs: [141], url: surgePadSparklyUrl }, surgePadVerbPad: { programs: [142], url: surgePadVerbPadUrl }, surgePadCrystals: { programs: [143], url: surgePadCrystalsUrl }, surgePadNewtonWasEvil: { programs: [144], url: surgePadNewtonWasEvilUrl }, surgePadStringPad: { programs: [145], url: surgePadStringPadUrl }, surgePadMwPulsating: { programs: [146], url: surgePadMwPulsatingUrl }, surgePadBellPad: { programs: [147], url: surgePadBellPadUrl }, surgePadBright: { programs: [148], url: surgePadBrightUrl }, surgePadFifths6: { programs: [149], url: surgePadFifths6Url }, surgePadClassicStrings: { programs: [150], url: surgePadClassicStringsUrl }, surgePadBowed: { programs: [151], url: surgePadBowedUrl }, surgePadPad2Mw: { programs: [152], url: surgePadPad2MwUrl },
  // 2026-10-25 Surge XT の鍵盤（バンク 1）
  surgeKeysDxEp: { programs: [153], url: surgeKeysDxEpUrl }, surgeKeysDxTonez: { programs: [154], url: surgeKeysDxTonezUrl }, surgeKeysNanowave2Oscs: { programs: [155], url: surgeKeysNanowave2OscsUrl }, surgeKeysBellKeys3135: { programs: [156], url: surgeKeysBellKeys3135Url }, surgeKeysElectricNightmares: { programs: [157], url: surgeKeysElectricNightmaresUrl }, surgeKeysGluckophone: { programs: [158], url: surgeKeysGluckophoneUrl }, surgeKeysFmPiano1: { programs: [159], url: surgeKeysFmPiano1Url }, surgeKeysNanowaveWithNimbus: { programs: [160], url: surgeKeysNanowaveWithNimbusUrl }, surgeKeysBellPiano: { programs: [161], url: surgeKeysBellPianoUrl }, surgeKeysAliasGlassPiano2: { programs: [162], url: surgeKeysAliasGlassPiano2Url }, surgeKeysFmEPiano135: { programs: [163], url: surgeKeysFmEPiano135Url }, surgeKeysDizzy: { programs: [164], url: surgeKeysDizzyUrl }, surgeKeysBellKeys2156: { programs: [165], url: surgeKeysBellKeys2156Url }, surgeKeysLightEp: { programs: [166], url: surgeKeysLightEpUrl },
  // 2026-10-25 Surge XT の和音の刻み（バンク 1）
  surgeChordPluckCharacter: { programs: [167], url: surgeChordPluckCharacterUrl }, surgeChordInsideThePlace: { programs: [168], url: surgeChordInsideThePlaceUrl }, surgeChordXyloChill: { programs: [169], url: surgeChordXyloChillUrl }, surgeChordMinorSynthPiano: { programs: [170], url: surgeChordMinorSynthPianoUrl }, surgeChord5thElement: { programs: [171], url: surgeChord5thElementUrl }, surgeChordVisitorPlayground: { programs: [172], url: surgeChordVisitorPlaygroundUrl }, surgeChordBellSquare2: { programs: [173], url: surgeChordBellSquare2Url }, surgeChordReset: { programs: [174], url: surgeChordResetUrl }, surgeChordFreeform: { programs: [175], url: surgeChordFreeformUrl }, surgeChordHappyOldVibe: { programs: [176], url: surgeChordHappyOldVibeUrl }, surgeChordQuasi: { programs: [177], url: surgeChordQuasiUrl }, surgeChordCall: { programs: [178], url: surgeChordCallUrl }, surgeChordUnisonMinority: { programs: [179], url: surgeChordUnisonMinorityUrl }, surgeChordMg: { programs: [180], url: surgeChordMgUrl }, surgeChordEldorado: { programs: [181], url: surgeChordEldoradoUrl },
  // 2026-10-25 Surge XT のベース（バンク 1）
  surgeBassPasty: { programs: [182], url: surgeBassPastyUrl }, surgeBassAnalogBassImaged: { programs: [183], url: surgeBassAnalogBassImagedUrl }, surgeBassCatBass: { programs: [184], url: surgeBassCatBassUrl }, surgeBassWarmSquare: { programs: [185], url: surgeBassWarmSquareUrl }, surgeBassEmulation: { programs: [186], url: surgeBassEmulationUrl }, surgeBassPop: { programs: [187], url: surgeBassPopUrl }, surgeBassModernDirtyFat: { programs: [188], url: surgeBassModernDirtyFatUrl },
  stringsSpiccato: { programs: [189], url: stringsSpiccatoUrl }, stringsTremolo: { programs: [190], url: stringsTremoloUrl },
  // 2026-11-11 カワイイ・フューチャーベースの音（バンク 1）
  kfbSupersaw: { programs: [191], url: kfbSupersawUrl }, kfbSupersawSwell: { programs: [192], url: kfbSupersawSwellUrl }, kfbSawStab: { programs: [193], url: kfbSawStabUrl }, kfbSquarePluck: { programs: [194], url: kfbSquarePluckUrl }, kfbGlocken: { programs: [196], url: kfbGlockenUrl }, kfbMusicBox: { programs: [197], url: kfbMusicBoxUrl }, kfbBrightBells: { programs: [198], url: kfbBrightBellsUrl }, kfbSquareLead: { programs: [199], url: kfbSquareLeadUrl }, kfbSineLead: { programs: [200], url: kfbSineLeadUrl }, kfbFormantLead: { programs: [201], url: kfbFormantLeadUrl }, kfbSub: { programs: [202], url: kfbSubUrl }, kawaiiFx: { programs: [203], url: kawaiiFxUrl },
  kfbDreamLead: { programs: [224], url: kfbDreamLeadUrl }, kfbWobbleLead: { programs: [225], url: kfbWobbleLeadUrl }, kfbFutureSax: { programs: [227], url: kfbFutureSaxUrl }, kfbSupersawWide: { programs: [228], url: kfbSupersawWideUrl }, kfbPowanChord: { programs: [229], url: kfbPowanChordUrl }, kfbScoopChord: { programs: [230], url: kfbScoopChordUrl }, kfb808Slide: { programs: [231], url: kfb808SlideUrl }, kfbMunchkinVox: { programs: [232], url: kfbMunchkinVoxUrl }, kfbToyPiano: { programs: [233], url: kfbToyPianoUrl }, kfbDigiMallet: { programs: [234], url: kfbDigiMalletUrl }, kfbFmBellPluck: { programs: [235], url: kfbFmBellPluckUrl }, kfbWarmDrive: { programs: [236], url: kfbWarmDriveUrl }, kfbReverseSwell: { programs: [237], url: kfbReverseSwellUrl }, kfbTransitionFx: { programs: [238], url: kfbTransitionFxUrl }, kfbBendSaw: { programs: [239], url: kfbBendSawUrl }, kfbMellowChord: { programs: [240], url: kfbMellowChordUrl }, kfbDropPluck: { programs: [241], url: kfbDropPluckUrl }, kfbCrushStab: { programs: [242], url: kfbCrushStabUrl }, kfbLaserBlip: { programs: [243], url: kfbLaserBlipUrl }, kfbVowelChoir: { programs: [244], url: kfbVowelChoirUrl }, kfbFilterDive: { programs: [245], url: kfbFilterDiveUrl }, kfbSnapPluck: { programs: [246], url: kfbSnapPluckUrl }, kfbChopAh: { programs: [247], url: kfbChopAhUrl }, kfbBellStack: { programs: [248], url: kfbBellStackUrl }, kfbSquareChord: { programs: [249], url: kfbSquareChordUrl }, kfbRubberBass: { programs: [250], url: kfbRubberBassUrl }, kfbTalkPluck: { programs: [251], url: kfbTalkPluckUrl }, kfbSynthBrass: { programs: [252], url: kfbSynthBrassUrl }, kfbTapeBox: { programs: [253], url: kfbTapeBoxUrl }, kfbShimmerPad: { programs: [254], url: kfbShimmerPadUrl }, kfbAnalogKeys: { programs: [255], url: kfbAnalogKeysUrl }, kfbTransitionFx2: { programs: [256], url: kfbTransitionFx2Url }, kfbDxTineEp: { programs: [257], url: kfbDxTineEpUrl }, kfbDxGlassEp: { programs: [258], url: kfbDxGlassEpUrl }, kfbDxBell: { programs: [259], url: kfbDxBellUrl }, kfbDxCrystal: { programs: [260], url: kfbDxCrystalUrl }, kfbDxFmBass: { programs: [261], url: kfbDxFmBassUrl }, kfbDxPluck: { programs: [262], url: kfbDxPluckUrl }, kfbOdinGlassybell: { programs: [263], url: kfbOdinGlassybellUrl }, kfbOdinEtherealBells: { programs: [264], url: kfbOdinEtherealBellsUrl }, kfbOdinSawPluck: { programs: [265], url: kfbOdinSawPluckUrl }, kfbOdinSynthwavePad: { programs: [266], url: kfbOdinSynthwavePadUrl }, kfbOdinFemaleAah: { programs: [267], url: kfbOdinFemaleAahUrl }, kfbOdinEdmLead: { programs: [268], url: kfbOdinEdmLeadUrl }, kfbOdinSquareLead: { programs: [269], url: kfbOdinSquareLeadUrl }, kfbOdinWobbleBass: { programs: [270], url: kfbOdinWobbleBassUrl }, kfbOdinToyPiano: { programs: [272], url: kfbOdinToyPianoUrl }, kfbVinylFx: { programs: [273], url: kfbVinylFxUrl }, kfbHazySinePluck: { programs: [274], url: kfbHazySinePluckUrl }, kfbVelocityFallPad: { programs: [275], url: kfbVelocityFallPadUrl }, kfbResoNoiseSynth: { programs: [276], url: kfbResoNoiseSynthUrl }, kfbResoNoiseHeavy: { programs: [277], url: kfbResoNoiseHeavyUrl }, kfbCoreReso: { programs: [278], url: kfbCoreResoUrl }, kfbProSupersaw: { programs: [279], url: kfbProSupersawUrl }, kfbProStab: { programs: [280], url: kfbProStabUrl }, kfbProWobble: { programs: [281], url: kfbProWobbleUrl }, kfbProVowelChord: { programs: [282], url: kfbProVowelChordUrl }, kfbProChipChord: { programs: [283], url: kfbProChipChordUrl }, kfbProSawPluck: { programs: [284], url: kfbProSawPluckUrl }, kfbProGlassPluck: { programs: [285], url: kfbProGlassPluckUrl }, kfbProTriPluck: { programs: [286], url: kfbProTriPluckUrl }, kfbProMallet: { programs: [287], url: kfbProMalletUrl }, kfbProCeleste: { programs: [288], url: kfbProCelesteUrl }, kfbProXylo: { programs: [289], url: kfbProXyloUrl }, kfbProEP: { programs: [290], url: kfbProEPUrl }, kfbProSawLead: { programs: [291], url: kfbProSawLeadUrl }, kfbProSquareLead: { programs: [292], url: kfbProSquareLeadUrl }, kfbProVoxLead: { programs: [293], url: kfbProVoxLeadUrl }, kfbProPwmLead: { programs: [294], url: kfbProPwmLeadUrl }, kfbProSub: { programs: [295], url: kfbProSubUrl }, kfbProGrowl: { programs: [296], url: kfbProGrowlUrl }, kfbProAirPad: { programs: [297], url: kfbProAirPadUrl }, kfbProSweep: { programs: [298], url: kfbProSweepUrl }, kfbLiveLead: { programs: [299], url: kfbLiveLeadUrl }, kfbBloomLayer: { programs: [300], url: kfbBloomLayerUrl }, kfbLiveKeys: { programs: [301], url: kfbLiveKeysUrl }, kfbLivePluck: { programs: [302], url: kfbLivePluckUrl }, kfbLiveBell: { programs: [303], url: kfbLiveBellUrl }, kfbLivePad: { programs: [304], url: kfbLivePadUrl }, kfbLiveSuper: { programs: [305], url: kfbLiveSuperUrl }, kfbLiveStab: { programs: [306], url: kfbLiveStabUrl }, kfbLiveVox: { programs: [307], url: kfbLiveVoxUrl }, kfbLiveSync: { programs: [308], url: kfbLiveSyncUrl }, kfbLiveBass: { programs: [309], url: kfbLiveBassUrl }, kfbLiveAir: { programs: [310], url: kfbLiveAirUrl }, kfbKawaiiChord: { programs: [311], url: kfbKawaiiChordUrl }, kfbKawaiiSwell: { programs: [312], url: kfbKawaiiSwellUrl }, kfbKawaiiPluck: { programs: [313], url: kfbKawaiiPluckUrl }, kfbKawaiiMusicBox: { programs: [314], url: kfbKawaiiMusicBoxUrl }, kfbKawaiiChop: { programs: [315], url: kfbKawaiiChopUrl }, kfbKawaiiLead: { programs: [316], url: kfbKawaiiLeadUrl }, kfbKawaiiSparkle: { programs: [317], url: kfbKawaiiSparkleUrl }, kfbKawaiiSub: { programs: [318], url: kfbKawaiiSubUrl }, kfbKawaiiPad: { programs: [319], url: kfbKawaiiPadUrl }, kfbKawaiiGrowl: { programs: [320], url: kfbKawaiiGrowlUrl }, kfbKawaiiBend: { programs: [321], url: kfbKawaiiBendUrl }, kfbKawaiiCelesta: { programs: [322], url: kfbKawaiiCelestaUrl }, kfbKawaiiToyPiano: { programs: [323], url: kfbKawaiiToyPianoUrl }, kfbKawaiiVoxPad: { programs: [324], url: kfbKawaiiVoxPadUrl }, kfbKawaiiChopNa: { programs: [325], url: kfbKawaiiChopNaUrl }, kfbKawaiiBrightLead: { programs: [326], url: kfbKawaiiBrightLeadUrl }, kfbKawaiiBellPad: { programs: [327], url: kfbKawaiiBellPadUrl }, kfbKawaiiStar: { programs: [328], url: kfbKawaiiStarUrl }, kfbKawaiiPluckBass: { programs: [329], url: kfbKawaiiPluckBassUrl }, kfbKawaiiHum: { programs: [330], url: kfbKawaiiHumUrl }, kfbStickerFx: { programs: [331], url: kfbStickerFxUrl }, kfbRainPinFx: { programs: [332], url: kfbRainPinFxUrl }, kfbParfaitFx: { programs: [333], url: kfbParfaitFxUrl }, kfbTeacherFx: { programs: [334], url: kfbTeacherFxUrl }, kfbGlassFx: { programs: [335], url: kfbGlassFxUrl }, kfbVillainFx: { programs: [336], url: kfbVillainFxUrl }, kfbRavenFx: { programs: [337], url: kfbRavenFxUrl }, kfbKeyFx: { programs: [338], url: kfbKeyFxUrl }, kfbShieldFx: { programs: [339], url: kfbShieldFxUrl }, kfbSlipFx: { programs: [340], url: kfbSlipFxUrl }, kfbGlitterPluck: { programs: [341], url: kfbGlitterPluckUrl }, kfbGlitterChord: { programs: [342], url: kfbGlitterChordUrl }, kfbBoltFx: { programs: [343], url: kfbBoltFxUrl }, kfbSodaFx: { programs: [344], url: kfbSodaFxUrl }, kfbHardKick: { programs: [345], url: kfbHardKickUrl }, kfbPunchKick: { programs: [346], url: kfbPunchKickUrl }, kfbTailBass: { programs: [347], url: kfbTailBassUrl }, kfbHardLead: { programs: [348], url: kfbHardLeadUrl }, kfbAnthemSaw: { programs: [349], url: kfbAnthemSawUrl }, kfbHardFx: { programs: [350], url: kfbHardFxUrl }, kfbDarkWide: { programs: [351], url: kfbDarkWideUrl }, kfbTriLead: { programs: [352], url: kfbTriLeadUrl }, kfbPulsePluck: { programs: [353], url: kfbPulsePluckUrl }, kfbSharpKick: { programs: [354], url: kfbSharpKickUrl }, kfbNumVoiceA: { programs: [355], url: kfbNumVoiceAUrl }, kfbNumVoiceU: { programs: [356], url: kfbNumVoiceUUrl }, kfbSawKeys: { programs: [357], url: kfbSawKeysUrl }, kfbPulseGlide: { programs: [358], url: kfbPulseGlideUrl }, kfbTwinSquare: { programs: [360], url: kfbTwinSquareUrl }, martinGuitar: { programs: [359], url: martinGuitarUrl },
  ocarina: { programs: [217], url: ocarinaVcslUrl }, harmonica: { programs: [218], url: harmonicaVcslUrl }, tubeGlock: { programs: [219], url: tubeGlockVcslUrl }, wineGlass: { programs: [220], url: wineGlassVcslUrl }, balafon: { programs: [221], url: balafonVcslUrl }, strumstick: { programs: [222], url: strumstickVcslUrl }, toysFx: { programs: [223], url: toysFxVcslUrl },
  kfbGrowlBass: { programs: [204], url: kfbGrowlBassUrl }, kfbNeuroBass: { programs: [205], url: kfbNeuroBassUrl }, kfbFmBass: { programs: [206], url: kfbFmBassUrl }, kfbHoover: { programs: [207], url: kfbHooverUrl }, kfbHardcoreLead: { programs: [208], url: kfbHardcoreLeadUrl }, kfbRaveStab: { programs: [209], url: kfbRaveStabUrl }, kfbChipLead: { programs: [210], url: kfbChipLeadUrl }, kfbTranceLead: { programs: [211], url: kfbTranceLeadUrl }, kfbGlassEp: { programs: [212], url: kfbGlassEpUrl }, kfbBoops: { programs: [213], url: kfbBoopsUrl }, kfbCharmOrgan: { programs: [214], url: kfbCharmOrganUrl }, kfbFlute: { programs: [215], url: kfbFluteUrl }, kfbSparklePad: { programs: [216], url: kfbSparklePadUrl },
  // 2026-10-25 Surge XT のプラック（バンク 1）
  surgePopcorn: { programs: [128], url: surgePopcornUrl }, surgeBell1: { programs: [129], url: surgeBell1Url }, surgeGuzheng: { programs: [130], url: surgeGuzhengUrl }, surgeRetroWave: { programs: [131], url: surgeRetroWaveUrl }, surgeConvex: { programs: [132], url: surgeConvexUrl }, surgeWoody: { programs: [133], url: surgeWoodyUrl }, surgeFantasyBell: { programs: [134], url: surgeFantasyBellUrl }, surgeNicePluck: { programs: [135], url: surgeNicePluckUrl }, surgeWaveguide: { programs: [136], url: surgeWaveguideUrl }, surgeFriendly: { programs: [137], url: surgeFriendlyUrl }, surgeMixedFeelings: { programs: [138], url: surgeMixedFeelingsUrl },
  pluckSynth: { programs: [85], url: pluckEdmUrl }, chipPulse25: { programs: [124], url: chip25Url }, chipPulse12: { programs: [125], url: chip12Url }, reeseBass: { programs: [34], url: reeseUrl }, fxElectro: { programs: [126], url: fxElectroUrl },
};
// 2026-12-30 プロ音源（見本帳の番号つき）: トラックの音色番号（400＋見本帳の番号）で鳴らす
for (const p of PRO_SOUNDS) if (p.program !== null && PRO_URL[p.no]) EXTRA_FONTS[`pro-${p.no}`] = { programs: [p.program], url: PRO_URL[p.no] };
function extrasFor(score: Score): string[] {
  return Object.keys(EXTRA_FONTS).filter((id) => (score.diGuitar && id.startsWith(`di-${score.diGuitar}`)) || score.tracks.some((t) => t.instrument === id || (typeof t.program === "number" && EXTRA_FONTS[id].programs.includes(t.program))));
}
let extraIds = "";
/** 音源を読む。読めないとき（ページ版に入っていない・通信が切れた）は、止まらずに標準の音で鳴らして、画面に知らせる */
function tryBytes(url: string): ArrayBuffer | null {
  if (!hasAsset(url)) { ui.status.textContent = "この画面には入っていない音源なので、その音だけ標準の音で鳴らします（パソコン版には入っています）"; return null; }
  try { return bytesOf(url).buffer as ArrayBuffer; } catch (e) { console.warn(e); ui.status.textContent = "一部の音源を読めなかったので、その音だけ標準の音で鳴らします。通信を確かめて、もう一度ためしてください"; return null; }
}
async function applyExtras(score: Score): Promise<void> {
  const want = extrasFor(score);
  if (want.join() === extraIds) return;
  // 変わった分だけを入れかえる（前は、使っていない音源も1つずつはずし直していて、そのたびに全部を読み直していた）
  const had = extraIds ? extraIds.split(",") : [];
  extraIds = want.join();
  await engine.setOverlaySoundfonts([
    ...had.filter((id) => !want.includes(id)).map((id): [string, null] => [`extra-${id}`, null]),
    ...want.filter((id) => !had.includes(id)).flatMap((id): [string, ArrayBuffer][] => { const b = tryBytes(EXTRA_FONTS[id].url); return b ? [[`extra-${id}`, b]] : []; }),
  ]);
}
/** 書き出し（WAV）に使う、追加の音源。 */
function overlayBuffers(score?: Score): ArrayBuffer[] {
  // シンセの音色（patch で選ぶ GM のシンセ・パッド・FX）は、いつも入れておく
  const extras = score ? extrasFor(score).map((id) => bytesOf(EXTRA_FONTS[id].url).buffer as ArrayBuffer) : [];
  return [...[drumsId, bassId, guitarId, orchId, pianoId].flatMap((id, i) => { const u = [DRUM_FONTS, BASS_FONTS, GUITAR_FONTS, ORCH_FONTS, PIANO_FONTS][i][id]?.url; return u ? [bytesOf(u).buffer as ArrayBuffer] : []; }), ...extras, bytesOf(synthsUrl).buffer as ArrayBuffer];
}
// 無料のアンプシミュレーター（NAM）: ビルドのときに埋め込んだワークレットとWASMを渡す
declare const __NAM_PROCESSOR__: string;
declare const __NAM_WASM__: string;
declare const __NAM_MODELS__: Record<string, { label: string; json: string }>;
const engine = new AudioEngine();
void applyOverlay("bass", bassId);
void applyOverlay("drums", drumsId);
void applyOverlay("guitar", guitarId);
void applyOverlay("orchestra", orchId);
void applyOverlay("piano", pianoId);
void engine.setOverlaySoundfont("synth", bytesOf(synthsUrl).buffer as ArrayBuffer);
let namHost: NamHost | null = null;
/** 同梱のNAMモデル（NAM作者のリポジトリにMITライセンスで入っている見本。docs/assets-credits.md）。キーは "builtin:〇〇"。 */
const BUILTIN_NAM: Record<string, { label: string; json: string }> = typeof __NAM_MODELS__ === "object" ? __NAM_MODELS__ : {};
/** 手元だけのモデル（"local:〇〇"）が、このビルドに入っていないときは、マーシャル系の歪み（builtin:jvm-g4）で代わりに鳴らす（素通しのクリーンにしない）。 */
function localNamFallback<T extends { tracks: { amp?: { model?: string } }[] }>(sc: T): T {
  for (const t of sc.tracks) if (t.amp?.model?.startsWith("local:") && !(t.amp.model in BUILTIN_NAM)) t.amp.model = "builtin:jvm-g4";
  return sc;
}
try {
  if (typeof __NAM_PROCESSOR__ === "string" && typeof __NAM_WASM__ === "string") {
    const bin = atob(__NAM_WASM__);
    const wasm = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) wasm[i] = bin.charCodeAt(i);
    globalThis.__namAssets = { processorUrl: __NAM_PROCESSOR__, wasm: wasm.buffer as ArrayBuffer };
    namHost = new NamHost();
    engine.setNamHost(namHost);
  }
} catch (error) {
  console.warn("アンプシミュレーター（NAM）を読み込めませんでした:", error);
}

const INSTRUMENTS: [Instrument, string][] = [
  ["kick", "バスドラム"], ["snare", "スネア"], ["hihat", "ハイハット"], ["crash", "クラッシュ"], ["tom", "タム"],
  ["bass", "ベース"], ["slap", "スラップベース"], ["guitar", "クリーンギター"], ["crunch", "クランチギター"], ["distGuitar", "ディストーションギター"], ["leadGuitar", "リードギター"], ["echoGuitar", "エコーギター"],
  ["keys", "エレピ"], ["piano", "ピアノ"], ["harpsichord", "チェンバロ"], ["strings", "弦楽"], ["pad", "パッド"], ["choir", "合唱"], ["brass", "ブラス"], ["lead", "リード"], ["bell", "鐘"],
  ["xylophone", "木琴（シロフォン）"], ["glockenspiel", "鉄琴（グロッケン）"], ["accordion", "アコーディオン"],
];
const DRUMS = new Set<string>(["kick", "snare", "hihat", "crash", "tom"]);
/** トラックの名前（プロ音源を選んでいるときは、その名前） */
const trackLabel = (t: Track): string => { const p = proOfProgram(t.program); return p ? `${p.name}` : instLabel(t.instrument); };
const instLabel = (i?: Instrument): string => INSTRUMENTS.find(([k]) => k === i)?.[1] ?? "音色なし";
const TONICS = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"];

interface State {
  score: Score;
  name: string;
  edition: "modern" | "ps2" | "real";
  selected: number;
  grid: number;
  noteLen: number;
  muted: Set<number>;
  solo: Set<number>;
  playing: boolean;
  paused: boolean;
  pausedAt: number;
  repeatOff: boolean;
  tool: "pen" | "select";
  chord: string;
  /** 選んでいる音（始まりの位置）。 */
  picked: number[];
  /** 最後にクリックした位置（貼り付け先）。 */
  cursor: number;
}
const state: State = { score: composeSong({ id: "new", title: "新しい曲", scene: "", style: "rock", tonic: "E", minor: true, bpm: 132, seed: 1 }), name: "新しい曲", edition: "real", selected: 0, grid: 0.25, noteLen: 0.5, muted: new Set(), solo: new Set(), playing: false, paused: false, pausedAt: 0, repeatOff: false, tool: "pen", chord: "none", picked: [], cursor: 0 };

// ── 小さなDOM道具 ──
function h<K extends keyof HTMLElementTagNameMap>(tag: K, attrs: Record<string, string> = {}, ...kids: (Node | string)[]): HTMLElementTagNameMap[K] {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "class") el.className = v;
    else el.setAttribute(k, v);
  }
  for (const c of kids) el.append(c);
  return el;
}
const mmss = (s: number): string => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
/**
 * ファイルに保存する。デスクトップ版は「名前を付けて保存」の画面、Chrome・Edge は保存先を選ぶ画面、
 * それ以外のブラウザは、ふつうのダウンロード（日本語のファイル名が使えないことがあるので、そのときは英数字の名前にする）。
 */
function download(name: string, data: BlobPart, type: string): void {
  void saveFile(name, new Blob([data], { type })).then((where) => {
    if (where) ui.status.textContent = `保存しました: ${where}`;
  }).catch((e: unknown) => {
    if ((e as Error).name !== "AbortError") ui.status.textContent = `保存できませんでした: ${(e as Error).message}`;
  });
}
async function saveFile(name: string, blob: Blob): Promise<string | null> {
  const desktopSave = (window as unknown as { sunshineDesktop?: { saveFile?(name: string, data: Uint8Array): Promise<string | null> } }).sunshineDesktop?.saveFile;
  if (desktopSave) return desktopSave(name, new Uint8Array(await blob.arrayBuffer()));
  // Claude の画面の中（Artifact）: 画面が出す「保存しますか」を通して保存する。WAV・MIDI・FLAC などは、そのままでは保存できない決まりなので、zip に入れる
  const claude = (window as unknown as { claude?: { use?(n: string): Promise<{ save(r: { filename: string; data: Blob }): Promise<unknown> } | null> } }).claude;
  const d = claude?.use ? await claude.use("downloads") : null;
  if (d) {
    const plain = /\.(json|txt|csv|zip|mp3|m4a|webm|png|jpe?g|svg|html|md)$/i.test(name);
    const file = plain ? { filename: name, data: blob } : { filename: `${name}.zip`, data: new Blob([storeZip(name, new Uint8Array(await blob.arrayBuffer())) as BlobPart], { type: "application/zip" }) };
    try {
      await d.save(file);
      return plain ? file.filename : `${file.filename}（開くと ${name} が入っています）`;
    } catch (e) {
      const code = (e as { code?: string }).code;
      if (code === "declined") return null;
      throw new Error(code === "rate_limited" ? "保存の確かめが開いたままです。少し待って、もう一度ためしてください" : code === "host_unavailable" ? "このアプリからは保存できません。ブラウザかパソコンで開いてください" : (e as Error).message ?? "保存できませんでした");
    }
  }
  const picker = (window as unknown as { showSaveFilePicker?: (o: unknown) => Promise<{ name: string; createWritable(): Promise<{ write(b: Blob): Promise<void>; close(): Promise<void> }> }> }).showSaveFilePicker;
  if (picker) {
    try {
      const ext = name.slice(name.lastIndexOf("."));
      const handle = await picker({ suggestedName: name, types: [{ description: ext, accept: { [blob.type || "application/octet-stream"]: [ext] } }] });
      const w = await handle.createWritable();
      await w.write(blob);
      await w.close();
      return handle.name;
    } catch (e) {
      if ((e as Error).name === "AbortError") throw e;
      // 保存先を選ぶ画面が使えないとき（操作から時間がたった・対応していない形式など）は、ふつうのダウンロードにする
    }
  }
  // eslint-disable-next-line no-control-regex
  const ascii = /^[\x20-\x7e]+$/.test(name) ? name : `sunshine-song-${new Date().toISOString().slice(0, 19).replace(/[-:T]/g, "")}${name.slice(name.lastIndexOf("."))}`;
  const url = URL.createObjectURL(blob);
  const a = h("a", { href: url, download: ascii });
  document.body.append(a);
  a.click();
  a.remove();
  window.setTimeout(() => URL.revokeObjectURL(url), 2000);
  return ascii;
}

// ── 再生 ──
function effectiveScore(): Score {
  const soloOn = state.solo.size > 0;
  const tracks = state.score.tracks.map((t, i) => ({ t, i })).filter(({ i }) => !state.muted.has(i) && (!soloOn || state.solo.has(i))).map(({ t }) => t);
  const base: Score = { ...state.score, tracks: tracks.length > 0 ? tracks : [{ waveform: "sine", volume: 0, notes: [{ note: REST, durationBeats: trackTotalBeats(state.score.tracks[0]) }] }] };
  // 同梱のNAMモデルは、プロジェクトには入れず、鳴らすときにだけ渡す
  const used = new Set(localNamFallback(base).tracks.map((t) => t.amp?.model).filter((m): m is string => !!m && m in BUILTIN_NAM));
  if (used.size) base.namModels = { ...(base.namModels ?? {}), ...Object.fromEntries([...used].map((k) => [k, BUILTIN_NAM[k].json])) };
  return state.edition === "ps2" ? ps2Edition(base) : state.edition === "real" ? realEdition(base) : base;
}
const clipPlayer = new ClipPlayer(() => engine.audioContext(), () => engine.clipDestination(), () => engine.getBgmPositionSec(), () => namHost);
function play(offset = 0): void {
  const score = effectiveScore();
  const go = (): void => { engine.playBgm(score, offset); clipPlayer.start(score); };
  if (extrasFor(score).join() !== extraIds) void applyExtras(score).then(go); else go();
  state.playing = true;
  state.paused = false;
  setPauseLook(false);
}
function restartHere(): void {
  if (state.playing && !state.paused) play(engine.getBgmPositionSec());
}
let restartTimer = 0;
function restartSoon(): void {
  window.clearTimeout(restartTimer);
  restartTimer = window.setTimeout(restartHere, 200);
}
function auditionNote(track: Track, noteName: string): void {
  const program = track.instrument ? GM_PROGRAM[track.instrument] : undefined;
  const drum = track.instrument !== undefined && DRUMS.has(track.instrument);
  engine.playSe({ tempoBpm: 240, loop: false, tracks: [{ waveform: track.waveform, instrument: track.instrument, gm: program ?? (drum ? 0 : undefined), gmDrum: drum || undefined, volume: Math.max(0.12, track.volume), notes: [{ note: noteName, durationBeats: 1 }] }] });
}

// ── 画面の部品 ──
const app = document.getElementById("app")!;
const ui = {
  status: h("div", { class: "muted" }),
  seek: h("input", { id: "seek", type: "range", min: "0", max: "100", step: "0.1", value: "0", "aria-label": "再生位置" }),
  time: h("span", { class: "time" }, "0:00 / 0:00"),
  playBtn: h("button", { class: "primary", type: "button" }, "▶ 再生"),
  pauseBtn: h("button", { type: "button" }, "一時停止"),
  stopBtn: h("button", { type: "button" }, "■ 停止"),
  trackBox: h("div", { class: "tracks" }),
  rollBox: h("div", { class: "rollbox", tabindex: "0", "aria-label": "ピアノロール" }),
  canvas: h("canvas"),
  info: h("div", { class: "muted" }),
};

/** 一時停止ボタンの見た目（記号だけにして、枠からはみ出さないようにする。意味は、ふきだしと読み上げで伝える）。 */
function setPauseLook(paused: boolean): void {
  ui.pauseBtn.textContent = paused ? "▶" : "❚❚";
  ui.pauseBtn.title = paused ? "再開" : "一時停止";
  ui.pauseBtn.setAttribute("aria-label", paused ? "再開" : "一時停止");
  ui.pauseBtn.classList.toggle("on", paused);
}
function field(label: string, control: HTMLElement): HTMLElement {
  return h("label", { class: "f" }, label, control);
}
function select(options: [string, string][], value: string): HTMLSelectElement {
  const s = h("select");
  for (const [v, l] of options) s.append(h("option", { value: v }, l));
  s.value = value;
  return s;
}

// 自動作曲のパネル
const styleSel = select(Object.entries(STYLE_LABEL).map(([k, v]) => [k, v] as [string, string]), "rock");
const tonicSel = select(TONICS.map((t) => [t, t] as [string, string]), "E");
const modeSel = select([["minor", "短調"], ["major", "長調"]], "minor");
const bpmIn = h("input", { type: "number", min: "50", max: "240", value: "132" });
const seedIn = h("input", { type: "number", min: "1", max: "999999", value: "1" });
const secIn = select([["60", "1分"], ["75", "1分15秒"], ["90", "1分半"]], "75");
const beatsSel = select([["4", "4拍子"], ["3", "3拍子"], ["7", "7拍子"]], "4");
const driveChk = h("input", { type: "checkbox" });
const finaleSel = select(FINALES.map((f) => [f.id, `${f.title}（${f.scene}）`] as [string, string]), FINALES[0].id);
const nameIn = h("input", { type: "text", value: state.name });

const ORCH_PROGRAMS = new Set([9, 12, 19, 20, 40, 41, 42, 43, 45, 47, 48, 49, 56, 57, 58, 60, 61, 68, 70, 71, 72, 73, 117, 118, 119, 120, 121]);
/**
 * ミキサーの新しい決まり（Score.mixRules: 2。2026-12-24）を入れても、いまの音が変わる所の数（3つの版のうち、いちばん多い数）。
 * 版（実楽器版など）で楽器やエフェクターが変わるので、どの版で鳴らしても変わらないときだけ「変わらない」と言えるように、3つとも数える。
 */
function mixRulesChangeAll(score: Score): { sends: number; layers: number } {
  let sends = 0, layers = 0;
  for (const sc of [score, ps2Edition(score), realEdition(score)]) {
    const c = mixRulesChange(sc);
    sends = Math.max(sends, c.sends);
    layers = Math.max(layers, c.layers);
  }
  return { sends, layers };
}
/**
 * 開いた曲・新しく作った曲に、ミキサーの決まりが書いていなくて、新しい決まりを入れても音が変わらないなら、入れておく。
 * （これから音量のつまみを動かしたときに、残響も一緒に動くように。音量を動かして仕上げてある曲は、音が変わるので、入れない。ミキサーのスイッチで入れられる）
 */
function adoptMixRules(score: Score): void {
  if (score.mixRules !== undefined) return;
  try {
    const c = mixRulesChangeAll(score);
    if (c.sends === 0 && c.layers === 0) score.mixRules = 2;
  } catch {
    // 数えられない曲は、そのまま（前の決まり）
  }
}
function loadScore(score: Score, name: string): void {
  // 曲が「patch で選んだ」オーケストラの楽器（バイオリン・チェロ・フルート・ホルンなど）を使うときは、オーケストラ音源を自動で選ぶ
  if (orchId === "std" && score.tracks.some((t) => t.program !== undefined && ORCH_PROGRAMS.has(t.program))) {
    void applyOverlay("orchestra", "vsco").then(() => { orchSel.value = orchId; });
  }
  engine.stopBgm();
  state.playing = false;
  adoptMixRules(score);
  state.score = score;
  state.name = name;
  state.selected = 0;
  state.picked = [];
  state.muted.clear();
  state.solo.clear();
  nameIn.value = name;
  renderAll();
  save();
}
function composeAuto(): void {
  const spec = { id: "new", title: nameIn.value || "新しい曲", scene: "", style: styleSel.value as Style, tonic: tonicSel.value, minor: modeSel.value === "minor", bpm: Number(bpmIn.value) || 120, seed: Number(seedIn.value) || 1, beats: Number(beatsSel.value) as 3 | 4 | 7, targetSec: Number(secIn.value), drive: driveChk.checked };
  loadScore(composeSong(spec), spec.title);
}
const useFieldsChk = h("input", { type: "checkbox" });
function composeSpecial(): void {
  const f = FINALES.find((x) => x.id === finaleSel.value)!;
  // 既定は、その型の調・テンポ・種のまま（速い曲は速く、遅い曲は遅く）。チェックすると、上の欄の値を使う
  const score = composeFinale(useFieldsChk.checked ? { ...f, tonic: tonicSel.value, bpm: Number(bpmIn.value) || f.bpm, seed: Number(seedIn.value) || f.seed } : f);
  loadScore(score, `${f.title}（特別曲）`);
}
const randomBtn = h("button", { type: "button" }, "🎲");
randomBtn.onclick = () => {
  seedIn.value = String(1 + Math.floor(Math.random() * 99999));
};

// 版・再生・書き出し
const editionSel = select([["modern", "現代的"], ["ps2", "PS2世代"], ["real", "実楽器（バンド・オーケストラ）"]], state.edition);
editionSel.onchange = () => {
  state.edition = editionSel.value as State["edition"];
  refreshGainUiSoon(); // 版で楽器の音色番号が変わると、同じ通り道になるトラックの組み合わせも変わる
  restartHere();
  save();
};
const soundfontSel = select(fontOptions(SOUNDFONTS), soundfontId);
soundfontSel.onchange = () => {
  const was = state.playing;
  void applySoundfont(soundfontSel.value as SoundfontId).then(() => { if (was) play(0); });
};
const bassSel = select(fontOptions(BASS_FONTS), bassId);
bassSel.onchange = () => { const was = state.playing; void applyOverlay("bass", bassSel.value).then(() => { if (was) play(0); }); };
const drumsSel = select(fontOptions(DRUM_FONTS), drumsId);
drumsSel.onchange = () => { const was = state.playing; void applyOverlay("drums", drumsSel.value).then(() => { if (was) play(0); }); };
const guitarSel = select(fontOptions(GUITAR_FONTS), guitarId);
guitarSel.onchange = () => { const was = state.playing; void applyOverlay("guitar", guitarSel.value).then(() => { if (was) play(0); }); };
const orchSel = select(fontOptions(ORCH_FONTS), orchId);
orchSel.onchange = () => { const was = state.playing; void applyOverlay("orchestra", orchSel.value).then(() => { if (was) play(0); }); };
const pianoSel = select(fontOptions(PIANO_FONTS), pianoId);
pianoSel.onchange = () => { const was = state.playing; void applyOverlay("piano", pianoSel.value).then(() => { if (was) play(0); }); };
// サウンドセット: 選ぶと、アンプ・音量・ミックス・ドラムの設定と、ベース・ドラム・ギターの音源をまとめて切りかえる（曲の中身＝音符は変えない）
const soundSetSel = select([["", "（選ばない）"], ...Object.values(SOUND_SETS).map((s) => [s.id, s.label] as [string, string])], "");
soundSetSel.title = "選ぶと、アンプ・音量・ミックス・ドラム・ベース／ドラム／ギターの音源をまとめて切りかえます。もとの曲の音量は、選びなおすと元に戻せません（先にプロジェクトを保存してください）";
/** サウンドセットが指定する音源（ベース・ドラム・ギター・オーケストラ・ピアノ）だけを当てはめる（音量・ミックスは変えない）。 */
function applySetOverlays(set: (typeof SOUND_SETS)[string]): Promise<void> {
  const o = set.overlays;
  return Promise.all([
    applyOverlay("bass", o.bass in BASS_FONTS ? o.bass : "std"), applyOverlay("drums", o.drums in DRUM_FONTS ? o.drums : "std"), applyOverlay("guitar", o.guitar in GUITAR_FONTS ? o.guitar : "std"),
    applyOverlay("orchestra", (o.orchestra ?? "std") in ORCH_FONTS ? o.orchestra ?? "std" : "std"), applyOverlay("piano", (o.piano ?? "std") in PIANO_FONTS ? o.piano ?? "std" : "std"),
  ]).then(() => { bassSel.value = bassId; drumsSel.value = drumsId; guitarSel.value = guitarId; orchSel.value = orchId; pianoSel.value = pianoId; });
}
soundSetSel.onchange = () => {
  const set = SOUND_SETS[soundSetSel.value];
  if (!set) return;
  const was = state.playing;
  state.score = applySoundSet(state.score, set);
  void applySetOverlays(set).then(() => {
    renderAll(); save();
    if (was) play(0);
  });
};
// 参考の音（2026-10-23）: 参考録音を測った数値で、ギター・ベース・ドラムなどの EQ を置きかえる（音符・音量は変えない）
const refToneSel = select([["", "（選ばない）"], ...Object.values(REF_TONES).map((t) => [t.id, t.label] as [string, string])], "");
refToneSel.title = "参考録音を測った数値で、ギター・ベース・ドラムの音の帯域（EQ）をまとめて置きかえます。音符と音量は変えません";
refToneSel.onchange = () => {
  const tone = REF_TONES[refToneSel.value];
  if (!tone) return;
  const was = state.playing;
  state.score = applyRefTone(state.score, tone);
  renderAll(); save();
  if (was) play(0);
};
const volIn = h("input", { type: "range", min: "0", max: "100", value: "60", "aria-label": "音量" });
volIn.oninput = () => engine.setBgmVolume(Number(volIn.value) / 100);
engine.setBgmVolume(0.6);

ui.playBtn.onclick = () => play(0);
ui.stopBtn.onclick = () => {
  engine.stopBgm();
  state.playing = false;
  state.paused = false;
  setPauseLook(false);
};
ui.pauseBtn.onclick = () => {
  if (!state.playing) return;
  if (!state.paused) {
    state.pausedAt = engine.getBgmPositionSec();
    engine.stopBgm();
    state.paused = true;
    setPauseLook(true);
  } else {
    play(state.pausedAt);
  }
};
let dragging = false;
ui.seek.oninput = () => {
  dragging = true;
  ui.time.textContent = `${mmss(Number((ui.seek as HTMLInputElement).value))} / ${mmss(getScoreDurationSec(state.score))}`;
};
ui.seek.onchange = () => {
  dragging = false;
  const pos = Number((ui.seek as HTMLInputElement).value);
  if (state.paused) state.pausedAt = pos;
  else if (state.playing) engine.seekBgm(pos);
  else play(pos);
};

function exportProject(): void {
  download(`${state.name || "song"}.sunshine-song.json`, JSON.stringify({ format: "sunshine-song", version: 1, name: state.name, edition: state.edition, sources: { bass: bassId, drums: drumsId, guitar: guitarId, orchestra: orchId, piano: pianoId }, score: state.score }), "application/json");
}
/** ファイルを開く: プロジェクト・ゲームの曲・AIソング・MIDI・アンプ定義。 */
function openFile(file: File): void {
  void file.arrayBuffer().then((buf) => {
    const head = new Uint8Array(buf.slice(0, 4));
    // MIDIかどうかは、ファイルの先頭（MThd）で見分ける
    if (String.fromCharCode(...head) === "MThd") openMidi(file.name, buf);
    else openJson(new TextDecoder().decode(buf));
  });
}
function openMidi(fileName: string, buf: ArrayBuffer): void {
  try {
    const r = midiToScore(new Uint8Array(buf));
    loadScore(r.score, fileName.replace(/\.midi?$/i, ""));
    ui.status.textContent = `MIDIを読み込みました（${r.notes}音・${r.score.tracks.length}トラック）${r.warnings.length ? "。注意: " + r.warnings.join(" / ") : ""}`;
  } catch (e) {
    ui.status.textContent = `読み込めませんでした: ${(e as Error).message}`;
  }
}
function openJson(text: string): void {
  try {
    const data = JSON.parse(text) as { format?: string; name?: string; title?: string; edition?: State["edition"]; score?: Score; parts?: unknown; chords?: unknown };
    if (data.format === "sunshine-amp") {
      addAmpPlugin(data, true);
      return;
    }
    if ((data.format === "sunshine-song" || data.format === "sunshine-game-song") && data.score) {
      if (data.edition) {
        state.edition = data.edition;
        editionSel.value = data.edition;
      }
      loadScore(data.score, data.name ?? data.title ?? "読み込んだ曲");
      // 保存したときの音源（ベース・ドラム・ギター・オーケストラ・ピアノ）に戻す。古いプロジェクトには無いので、あるときだけ
      const src = data.sources as Record<string, string> | undefined;
      if (src && typeof src === "object") {
        void Promise.all([
          applyOverlay("bass", src.bass in BASS_FONTS ? src.bass : bassId), applyOverlay("drums", src.drums in DRUM_FONTS ? src.drums : drumsId), applyOverlay("guitar", src.guitar in GUITAR_FONTS ? src.guitar : guitarId),
          applyOverlay("orchestra", src.orchestra in ORCH_FONTS ? src.orchestra : orchId), applyOverlay("piano", src.piano in PIANO_FONTS ? src.piano : pianoId),
        ]).then(() => { bassSel.value = bassId; drumsSel.value = drumsId; guitarSel.value = guitarId; orchSel.value = orchId; pianoSel.value = pianoId; });
      }
      return;
    }
    if (Array.isArray(data.parts) && typeof data.chords === "string") {
      const r = aiSongToScore(data);
      loadScore(r.score, r.song.title || "読み込んだ曲");
      return;
    }
    throw new Error("知らない形式です（作曲ソフトのプロジェクト・ゲームの曲・AIソング・MIDI・アンプ定義が開けます）");
  } catch (e) {
    ui.status.textContent = `読み込めませんでした: ${(e as Error).message}`;
  }
}
const fileIn = h("input", { type: "file", accept: ".json,.mid,.midi,application/json,audio/midi", hidden: "" });
fileIn.onchange = () => {
  const f = fileIn.files?.[0];
  if (f) openFile(f);
  fileIn.value = "";
};

// ── 横棒（トラック一覧の音量・左右）。目盛りは、つまみと同じ 1〜1000 ──
/** 横棒1本。el＝画面に置く部品（名前と値の小さな字＋棒）、set＝外から値を合わせる（ほかの所で同じ値を変えたとき。on は呼ばれない）。 */
interface Bar { el: HTMLElement; set(value: number): void }
/** トラック一覧の「音量（dB）」の横棒（トラックごと）。同じ通り道のトラックは、同じ値で一緒に動く。 */
const trackGainBars = new Map<number, Bar>();
/** ミキサーの「音量（dB）」のつまみ（通り道ごと。キーは、まとまりの最初のトラック番号）。 */
const groupGainKnobs = new Map<number, KnobHandle>();
/** いま選んでいるトラックの、左右の位置の横棒とつまみ。 */
let selPanBar: Bar | null = null;
let selPanKnob: KnobHandle | null = null;
/** 左右の位置の文字（-1〜1 → 「左 35」「まん中」「右 20」）。 */
function panText(v: number): string {
  const n = Math.round(Math.abs(v) * 1000) / 10;
  return n === 0 ? "まん中" : `${v < 0 ? "左" : "右"} ${n}`;
}
/** 音量（dB）の文字（「+3.5dB」「0dB」「-12dB」）。 */
const gainText = (v: number): string => formatKnobValue(v, TRACK_KNOBS.gain, "dB", true);
/**
 * 1〜1000 の横棒。cls＝見た目の名前、label＝何の棒か、on＝動かしたとき、note＝ふきだしの後ろに足す説明（出すたびに作り直す）、short＝棒の上に出す短い名前。
 * 「そのまま」の値（まん中）がある棒は、指やマウスでなぞっている間だけ、まん中の近くで 500 に吸いつく（棒が短くても、まん中に合わせられる）。
 */
function bar(cls: string, label: string, scale: KnobScale, value: number, on: (v: number) => void, text?: (v: number) => string, note?: () => string, short = label): Bar {
  const input = h("input", { type: "range", class: cls, min: "1", max: "1000", step: "1", value: String(valueToKnob(value, scale)), "aria-label": label });
  // 棒の上に、名前といまの値を小さく出す（スマホには、マウスを乗せたときのふきだしが無いので、これが無いと何の棒か分からない）
  const cap = h("span", { class: "cap" });
  const show = (v: number): void => {
    const t = text ? text(v) : formatKnobValue(v, scale);
    cap.textContent = `${short} ${t}`;
    input.title = `${label}: ${t}（目盛り ${valueToKnob(v, scale)}）${note ? note() : ""}`;
  };
  show(value);
  let pointing = false;
  input.addEventListener("pointerdown", () => { pointing = true; });
  for (const ev of ["pointerup", "pointercancel", "blur"] as const) input.addEventListener(ev, () => { pointing = false; });
  input.oninput = () => {
    let p = Number(input.value);
    if (pointing && scale.center !== undefined && Math.abs(p - 500) <= 15) { p = 500; input.value = "500"; }
    const v = knobToValue(p, scale);
    show(v);
    on(v);
  };
  return { el: h("div", { class: `trk-bar ${cls}-box` }, cap, input), set: (v) => { input.value = String(valueToKnob(v, scale)); show(v); } };
}

// ── 音量（dB）のまとまり（同じ通り道＝MIDI チャンネルを使うトラック。src/audio/mix-groups.ts） ──
/** 画面で選んでいる版（実楽器版など）をかけた曲。ミュート・ソロは入れない（まとまりは、鳴らしていないトラックも含めて決める）。 */
function editedScore(): Score {
  const base = state.score;
  return state.edition === "ps2" ? ps2Edition(base) : state.edition === "real" ? realEdition(base) : base;
}
/** まとまりを決める材料（版・曲調・トラックの音符以外の全部）を、1つの文字にしたもの。同じなら、まとまりも同じ。 */
function mixGroupsSignature(): string {
  const sc = state.score;
  // 曲の設定は、数・文字・はい／いいえ のものを全部（曲調 style・音色 tone・synth などで、楽器の音色番号が変わり、まとまりも変わる）
  const top = Object.entries(sc).filter(([k, v]) => k !== "tracks" && (v === null || typeof v !== "object"));
  return JSON.stringify([state.edition, top, sc.tracks.map((t) => JSON.stringify(t, (k, v) => (k === "notes" ? undefined : v)))]);
}
let mixGroupsMemo: { sig: string; groups: MixGroup[] } | null = null;
/** いまの曲のまとまり。材料が変わったときだけ、数え直す。 */
function mixGroups(): MixGroup[] {
  const sig = mixGroupsSignature();
  if (!mixGroupsMemo || mixGroupsMemo.sig !== sig) mixGroupsMemo = { sig, groups: mixGroupsOf(editedScore(), state.score.tracks.length) };
  return mixGroupsMemo.groups;
}
/** トラック i が入っているまとまり。 */
function mixGroupOf(i: number): MixGroup {
  return mixGroups().find((g) => g.tracks.includes(i)) ?? { tracks: [i], drum: false };
}
/** まとまりの名前（「14・16. ブラス」「1〜4. ドラム」）。 */
function mixGroupLabel(g: MixGroup): string {
  return `${trackNumbersLabel(g.tracks)}. ${g.drum ? "ドラム" : instLabel(state.score.tracks[g.tracks[0]]?.instrument)}`;
}
/** 一緒に動くトラックがあるときの説明（ふきだし用）。 */
function mixGroupNote(g: MixGroup): string {
  if (g.tracks.length < 2) return "";
  return g.drum ? `。ドラム（トラック ${trackNumbersLabel(g.tracks)}）は、まとめて1つの音量です` : `。トラック ${trackNumbersLabel(g.tracks)} は、楽器と左右の位置が同じなので、一緒に動きます`;
}
/** トラック i のまとまりの音量（dB）を変える。from＝いま動かしている部品（それ以外の、同じ値を出している部品を合わせる）。 */
function setTrackGain(i: number, db: number, from?: Bar | KnobHandle): void {
  const g = mixGroupOf(i);
  setGroupGainDb(state.score.tracks, g, db);
  for (const m of g.tracks) {
    const b = trackGainBars.get(m);
    if (b && b !== from) b.set(db);
  }
  const k = groupGainKnobs.get(g.tracks[0]);
  if (k && k !== from) k.setValue(db);
  // ミキサーの決まりのスイッチの説明（音量を動かしてある所の数）を合わせる
  refreshMixRules();
  restartSoon();
  save();
}
/**
 * 左右の位置・空気感・楽器などを変えたあとに呼ぶ。まとまりが変わっていたら、ミキサーの音量の列を描き直し、トラック一覧の横棒を合わせる。
 * なぞっている途中で何度も呼ばれるので、少し待ってからまとめて行う。
 */
let gainUiTimer = 0;
let gainUiSig = "";
function refreshGainUiSoon(): void {
  window.clearTimeout(gainUiTimer);
  gainUiTimer = window.setTimeout(() => {
    if (JSON.stringify(mixGroups()) !== gainUiSig) renderGainRow();
    refreshMixRules();
  }, 250);
}

// ── トラック一覧 ──
function renderTracks(): void {
  ui.trackBox.replaceChildren();
  trackGainBars.clear();
  selPanBar = null;
  const groups = mixGroups();
  state.score.tracks.forEach((t, i) => {
    const row = h("div", { class: `trk${i === state.selected ? " sel" : ""}` });
    const nm = h("div", { class: "nm", title: "クリックでピアノロールに表示" }, `${i + 1}. ${trackLabel(t)}`);
    nm.onclick = () => {
      state.selected = i;
      state.picked = [];
      renderTracks();
      renderAmp();
      drawRoll();
      renderPro();
    };
    const inst = select(INSTRUMENTS.map(([k, l]) => [k, l] as [string, string]), t.instrument ?? "lead");
    inst.onchange = () => {
      t.instrument = inst.value as Instrument;
      delete t.program;
      renderTracks();
      renderPro();
      renderAmp(); // ミキサーの名前・まとまり・「弾く強さ」の頭打ちの値は、楽器で変わる
      restartSoon();
      save();
    };
    // 音量・左右の横棒も 1〜1000（ミキサーのつまみと同じ目盛り。動かすと、つまみの側も合わせる）
    // 音量は dB（500＝そのまま。gainDb）。2026-12-23: これまでの横棒は volume（弾く強さ。0.2〜0.25 で頭打ち・0 でも消えない）を動かしていて、
    // 回しても音が変わらない所が多かった。弾く強さは、ミキサーの「弾く強さ」のつまみに移した
    const group = groups.find((g) => g.tracks.includes(i)) ?? { tracks: [i], drum: false };
    const vol: Bar = bar("trk-vol", "音量", TRACK_KNOBS.gain, groupGainDb(state.score.tracks, group), (v) => setTrackGain(i, v, vol), gainText, () => mixGroupNote(mixGroupOf(i)));
    trackGainBars.set(i, vol);
    const pan = bar("trk-pan", "左右の位置", PAN_SCALE, t.pan ?? 0, (v) => {
      t.pan = v;
      if (i === state.selected) selPanKnob?.setValue(v);
      refreshGainUiSoon();
      restartSoon();
      save();
    }, panText, undefined, "左右");
    if (i === state.selected) selPanBar = pan;
    const mute = h("button", { type: "button", class: state.muted.has(i) ? "on" : "", title: "ミュート" }, "M");
    mute.onclick = () => {
      if (state.muted.has(i)) state.muted.delete(i);
      else state.muted.add(i);
      renderTracks();
      restartSoon();
    };
    const solo = h("button", { type: "button", class: state.solo.has(i) ? "on" : "", title: "ソロ" }, "S");
    solo.onclick = () => {
      if (state.solo.has(i)) state.solo.delete(i);
      else state.solo.add(i);
      renderTracks();
      restartSoon();
    };
    const del = h("button", { type: "button", title: "このトラックを消す" }, "✕");
    del.onclick = () => {
      if (state.score.tracks.length <= 1) return;
      state.score.tracks.splice(i, 1);
      state.muted.clear();
      state.solo.clear();
      state.selected = Math.min(state.selected, state.score.tracks.length - 1);
      renderAll();
      restartSoon();
      save();
    };
    row.append(nm, inst, vol.el, pan.el, h("div", { class: "bt" }, mute, solo, del));
    ui.trackBox.append(row);
  });
}
// ── プロ音源（見本帳の番号つき。2026-12-30 人間「最新の音源、作曲ソフトで使える用にして」） ──
const proBox = h("div", { class: "pro" });
let proCat = "シンセ";
let proDemoTimer = 0;
/** 試し聞き: 曲を止めて、短いフレーズを鳴らす。ドラムは、聞き終わったら元のドラム音源に戻す */
async function playProDemo(p: ProSound): Promise<void> {
  window.clearTimeout(proDemoTimer);
  engine.stopBgm();
  state.playing = false;
  const score = proDemo(p);
  const back = drumsId;
  if (p.program === null) await engine.setOverlaySoundfont("drums", tryBytes(PRO_URL[p.no]));
  await applyExtras(score);
  engine.playBgm(realEdition(score), 0);
  const ms = getScoreDurationSec(score) * 1000 + 1500;
  proDemoTimer = window.setTimeout(() => { engine.stopBgm(); if (p.program === null) void applyOverlay("drums", back); }, ms);
}
/** 選んだ音を使う: ドラムは曲ぜんたい、ほかは、いま選んでいるトラック */
async function usePro(p: ProSound): Promise<void> {
  const was = state.playing;
  if (p.program === null) {
    window.clearTimeout(proDemoTimer);
    await applyOverlay("drums", `pro-${p.no}`);
    drumsSel.value = drumsId;
  } else {
    const t = state.score.tracks[state.selected];
    if (!t || (t.instrument && DRUMS.has(t.instrument))) { ui.status.textContent = "ドラムのトラックには使えません。上のトラック一覧で、ほかのトラックを選んでください"; renderPro("ドラムのトラックには使えません。上のトラック一覧で、ほかのトラックを選んでください"); return; }
    applyPro(t, p);
    renderAll();
    save();
  }
  if (was) play(p.program === null ? 0 : engine.getBgmPositionSec());
  renderPro();
}
function renderPro(warn = ""): void {
  const t = state.score.tracks[state.selected];
  const cur = proOfProgram(t?.program);
  const drumNow = /^pro-(\d+)$/.exec(drumsId)?.[1];
  const tabs = h("div", { class: "pro-tabs" });
  for (const c of PRO_CATS) {
    const b = h("button", { type: "button", class: c === proCat ? "on" : "" }, c);
    b.onclick = () => { proCat = c; renderPro(); };
    tabs.append(b);
  }
  const target = proCat === "ドラム" ? `曲ぜんたいのドラムが変わります。いま: ${DRUM_FONTS[drumsId]?.label ?? "標準"}` : `いま選んでいるトラック（${state.selected + 1}. ${t ? trackLabel(t) : "なし"}）の音が変わります`;
  const listBox = h("div", { class: "pro-list" });
  for (const p of PRO_SOUNDS.filter((q) => q.cat === proCat)) {
    const on = p.program === null ? drumNow === String(p.no) : cur?.no === p.no;
    const demo = h("button", { type: "button", "aria-label": `${p.name}を試し聞き` }, "▶ 試し聞き");
    demo.onclick = () => { void playProDemo(p); };
    const use = h("button", { type: "button", class: on ? "on" : "primary", "aria-label": `${p.name}を使う` }, on ? "使っています" : "使う");
    use.onclick = () => { void usePro(p); };
    listBox.append(h("div", { class: `pro-item${on ? " sel" : ""}` }, h("div", { class: "pro-txt" }, h("div", { class: "pro-name" }, h("span", { class: "pro-no" }, String(p.no)), p.name), h("div", { class: "muted" }, p.desc)), h("div", { class: "pro-bt" }, demo, use)));
  }
  // 使っている音のクレジット（CC BY の録音は、曲を公開するときに名前を書く決まり）
  const cr = proCredits(state.score, drumsId);
  const credit = h("div", { class: "pro-credit" });
  if (cr.length) {
    const copy = h("button", { type: "button" }, "コピー");
    copy.onclick = () => { navigator.clipboard?.writeText(cr.join("\n")).then(() => (copy.textContent = "コピーしました"), () => (copy.textContent = "文字を長押しで選んでください")); };
    credit.append(h("div", { class: "pro-credit-h" }, h("span", {}, "この曲を公開するときに書くクレジット"), copy), h("div", { class: "pro-credit-t" }, cr.join("\n")));
  }
  proBox.replaceChildren(tabs, h("div", { class: warn ? "pro-warn" : "muted", style: "margin:8px 0" }, warn || target), listBox, credit);
}
const addTrackBtn = h("button", { type: "button" }, "＋ トラックを足す");
addTrackBtn.onclick = () => {
  const total = trackTotalBeats(state.score.tracks[0]);
  state.score.tracks.push({ waveform: "triangle", instrument: "piano", volume: 0.15, notes: [{ note: REST, durationBeats: total }] });
  state.selected = state.score.tracks.length - 1;
  // 足したトラックが、いまあるトラックと同じ通り道に入ったら、その通り道の音量（dB）を、足したトラックにも持たせる
  const joined = mixGroupOf(state.selected);
  setGroupGainDb(state.score.tracks, joined, groupGainDb(state.score.tracks, joined));
  renderAll();
  save();
};

// ── ピアノロール ──
const PX = 16;
const ROW = 12;
function css(name: string): string {
  return getComputedStyle(document.documentElement).getPropertyValue(name).trim() || "#888";
}
function rollRange(t: Track): { lo: number; hi: number } {
  const notes = trackToNotes(t).map((n) => noteNameToMidi(n.note));
  if (t.instrument && DRUMS.has(t.instrument)) {
    const m = notes[0] ?? 36;
    return { lo: m, hi: m };
  }
  const lo = Math.min(...notes, 60) - 4;
  const hi = Math.max(...notes, 72) + 4;
  return { lo: Math.max(12, Math.min(lo, hi - 24)), hi: Math.min(108, Math.max(hi, lo + 24)) };
}
/** 和音の相手のトラック: 選んだトラックのすぐ後ろに続く、同じ楽器のトラック。 */
function companions(index: number): number[] {
  const tracks = state.score.tracks;
  const inst = tracks[index]?.instrument;
  const out: number[] = [];
  for (let k = index + 1; k < tracks.length && tracks[k].instrument === inst; k++) out.push(k);
  return out;
}
const isDrum = (t: Track): boolean => t.instrument !== undefined && DRUMS.has(t.instrument);
const transpose = (note: string, semi: number): string => midiToName(Math.max(12, Math.min(108, noteNameToMidi(note) + semi)));

function drawRoll(): void {
  const t = state.score.tracks[state.selected];
  const total = trackTotalBeats(t);
  const ghosts = isDrum(t) ? [] : companions(state.selected).map((k) => state.score.tracks[k]);
  const { lo, hi } = rollRange({ ...t, notes: [...t.notes, ...ghosts.flatMap((g) => g.notes)] });
  const rows = hi - lo + 1;
  const canvas = ui.canvas;
  canvas.width = Math.ceil(total * PX);
  canvas.height = Math.max(rows * ROW, ROW * 3);
  const ctx = canvas.getContext("2d")!;
  ctx.fillStyle = css("--roll-bg");
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  for (let m = lo; m <= hi; m++) {
    const y = (hi - m) * ROW;
    if ([1, 3, 6, 8, 10].includes(m % 12)) {
      ctx.fillStyle = css("--roll-black");
      ctx.fillRect(0, y, canvas.width, ROW);
    }
    if (m % 12 === 0) {
      ctx.fillStyle = css("--muted");
      ctx.font = "10px sans-serif";
      ctx.fillText(midiToName(m), 3, y + ROW - 2);
    }
  }
  // 拍子に合わせて、小節線（明るい線）と拍の線を引く
  const sig = timeSignatureOf(state.score);
  const bar = barBeats(sig);
  const unit = unitBeats(sig);
  for (let k = 0; k * unit <= total + 1e-9; k++) {
    const b = k * unit;
    const isBar = Math.abs(b / bar - Math.round(b / bar)) < 1e-6;
    ctx.fillStyle = isBar ? css("--roll-bar") : css("--roll-beat");
    ctx.fillRect(Math.round(b * PX), 0, isBar ? 2 : 1, canvas.height);
    if (isBar) {
      ctx.fillStyle = css("--muted");
      ctx.font = "9px monospace";
      ctx.fillText(String(Math.round(b / bar) + 1), Math.round(b * PX) + 3, 9);
    }
  }
  // 和音の相手のトラックの音は、うすく描く
  ctx.globalAlpha = 0.35;
  ctx.fillStyle = css("--note");
  for (const g of ghosts) {
    for (const n of trackToNotes(g)) ctx.fillRect(n.start * PX, (hi - noteNameToMidi(n.note)) * ROW + 1, Math.max(3, n.dur * PX - 1), ROW - 2);
  }
  ctx.globalAlpha = 1;
  const sel = new Set(state.picked);
  // 音は、ほのかに光らせる
  ctx.shadowBlur = 6;
  for (const n of trackToNotes(t)) {
    const y = isDrum(t) ? 0 : (hi - noteNameToMidi(n.note)) * ROW;
    const chosen = sel.has(n.start);
    ctx.fillStyle = chosen ? css("--note-sel") : css("--note");
    ctx.shadowColor = ctx.fillStyle;
    ctx.strokeStyle = chosen ? css("--note-sel-edge") : css("--note-edge");
    ctx.fillRect(n.start * PX, y + 1, Math.max(3, n.dur * PX - 1), ROW - 2);
    ctx.strokeRect(n.start * PX + 0.5, y + 1.5, Math.max(3, n.dur * PX - 1) - 1, ROW - 3);
  }
  ctx.shadowBlur = 0;
  if (box) {
    ctx.strokeStyle = css("--note-sel-edge");
    ctx.setLineDash([4, 3]);
    ctx.strokeRect(Math.min(box.x0, box.x1) + 0.5, Math.min(box.y0, box.y1) + 0.5, Math.abs(box.x1 - box.x0), Math.abs(box.y1 - box.y0));
    ctx.setLineDash([]);
  }
  const help = state.tool === "select"
    ? "ドラッグで囲んで選ぶ／音をクリックで選ぶ（Shiftで追加）／選んだ音をドラッグで移動／Delete・矢印・Ctrl+C・Ctrl+V・Ctrl+D"
    : "クリックで音を足す／音の上をクリックで消す／音の右はしをドラッグで長さを変える";
  const chordInfo = ghosts.length > 0 ? `｜和音の相手: ${companions(state.selected).map((k) => k + 1).join("・")}番` : "";
  ui.info.textContent = `${instLabel(t.instrument)}（${trackToNotes(t).length}音・${Math.round(total)}拍${state.picked.length ? `・${state.picked.length}音を選択中` : ""}）${chordInfo}｜${help}`;
  (canvas as HTMLCanvasElement & { __hi?: number }).__hi = hi;
}
const EDGE_PX = 6;
let resizing: { start: number } | null = null;
let downAt: { x: number; y: number; shift: boolean } | null = null;
let box: { x0: number; y0: number; x1: number; y1: number } | null = null;
let dragging2: { x0: number; y0: number; orig: Track; starts: number[] } | null = null;
function rollPoint(ev: MouseEvent): { x: number; y: number; hi: number } {
  const rect = ui.canvas.getBoundingClientRect();
  const hi = (ui.canvas as HTMLCanvasElement & { __hi?: number }).__hi ?? 84;
  return { x: ev.clientX - rect.left, y: ev.clientY - rect.top, hi };
}
/** 音の右のはしの近くなら、その音の始まりの位置を返す（長さの変更用）。 */
function edgeHit(t: Track, x: number, y: number, hi: number): number | null {
  for (const n of trackToNotes(t)) {
    const yTop = isDrum(t) ? 0 : (hi - noteNameToMidi(n.note)) * ROW;
    const end = (n.start + n.dur) * PX;
    if (Math.abs(x - end) <= EDGE_PX && x >= n.start * PX && (isDrum(t) || (y >= yTop && y < yTop + ROW))) return n.start;
  }
  return null;
}
/** その点にある音（始まりの位置）。 */
function noteHit(t: Track, x: number, y: number, hi: number): number | null {
  const beat = x / PX;
  for (const n of trackToNotes(t)) {
    const yTop = isDrum(t) ? 0 : (hi - noteNameToMidi(n.note)) * ROW;
    if (beat >= n.start && beat < n.start + n.dur && (isDrum(t) || (y >= yTop && y < yTop + ROW))) return n.start;
  }
  return null;
}
function commitTrack(next: Track): void {
  state.score.tracks[state.selected] = next;
  drawRoll();
  renderTracks();
}
function edited(): void {
  drawRoll();
  renderTracks();
  restartSoon();
  save();
}
ui.canvas.onmousemove = (ev) => {
  const t = state.score.tracks[state.selected];
  const { x, y, hi } = rollPoint(ev);
  if (resizing) {
    const dur = Math.max(state.grid, Math.round((x / PX - resizing.start) / state.grid) * state.grid);
    commitTrack(resizeNote(t, resizing.start, dur, trackTotalBeats(t)));
    return;
  }
  if (dragging2) {
    const dBeat = Math.round((x - dragging2.x0) / PX / state.grid) * state.grid;
    const dSemi = isDrum(t) ? 0 : -Math.round((y - dragging2.y0) / ROW);
    const r = moveNotes(dragging2.orig, dragging2.starts, dBeat, dSemi, transpose);
    state.picked = r.starts;
    commitTrack(r.track);
    return;
  }
  if (box) {
    box.x1 = x;
    box.y1 = y;
    drawRoll();
    return;
  }
  ui.canvas.style.cursor = edgeHit(t, x, y, hi) !== null ? "ew-resize" : state.tool === "select" ? (noteHit(t, x, y, hi) !== null ? "move" : "default") : "crosshair";
};
ui.canvas.onmousedown = (ev) => {
  ui.rollBox.focus();
  const t = state.score.tracks[state.selected];
  const { x, y, hi } = rollPoint(ev);
  downAt = { x, y, shift: ev.shiftKey };
  const edge = edgeHit(t, x, y, hi);
  if (edge !== null) {
    resizing = { start: edge };
    return;
  }
  if (state.tool !== "select") return;
  const hit = noteHit(t, x, y, hi);
  if (hit !== null) {
    if (ev.shiftKey) {
      state.picked = state.picked.includes(hit) ? state.picked.filter((s) => s !== hit) : [...state.picked, hit];
    } else if (!state.picked.includes(hit)) {
      state.picked = [hit];
    }
    dragging2 = { x0: x, y0: y, orig: t, starts: [...state.picked] };
    drawRoll();
  } else {
    box = { x0: x, y0: y, x1: x, y1: y };
  }
};
window.addEventListener("mouseup", (ev) => {
  const down = downAt;
  downAt = null;
  if (resizing || dragging2) {
    resizing = null;
    dragging2 = null;
    edited();
    return;
  }
  if (box) {
    const t = state.score.tracks[state.selected];
    const hi = (ui.canvas as HTMLCanvasElement & { __hi?: number }).__hi ?? 84;
    const b = box;
    box = null;
    const found = notesInRange(t, b.x0 / PX, b.x1 / PX, hi - b.y0 / ROW + 1, hi - b.y1 / ROW, isDrum(t) ? () => 0 : noteNameToMidi);
    const inRange = isDrum(t) ? notesInRange(t, b.x0 / PX, b.x1 / PX) : found;
    state.picked = down?.shift ? [...new Set([...state.picked, ...inRange])] : inRange;
    state.cursor = Math.floor(Math.min(b.x0, b.x1) / PX / state.grid) * state.grid;
    drawRoll();
    return;
  }
  if (!down || ev.target !== ui.canvas || state.tool !== "pen") return;
  const t = state.score.tracks[state.selected];
  const { x, y, hi } = rollPoint(ev);
  const beat = Math.floor(x / PX / state.grid) * state.grid;
  const midi = isDrum(t) ? hi : hi - Math.floor(y / ROW);
  state.cursor = beat;
  penClick(beat, midi);
});

/** 和音の相手のトラックを、count 本になるまで足す（同じ楽器・同じアンプで、少し小さい音）。 */
function ensureCompanions(index: number, count: number): number[] {
  let partners = companions(index);
  const t = state.score.tracks[index];
  const total = trackTotalBeats(t);
  while (partners.length < count) {
    state.score.tracks.splice(index + partners.length + 1, 0, { ...t, amp: t.amp ? { ...t.amp } : undefined, volume: Math.max(0.06, t.volume * 0.8), notes: [{ note: REST, durationBeats: total }] });
    state.muted.clear();
    state.solo.clear();
    partners = companions(index);
  }
  return partners;
}

/** ペンの1クリック: 単音なら足す／消す。和音なら、根音をこのトラックに、ほかの音を和音の相手のトラックに入れる（なければ作る）。 */
function penClick(beat: number, midi: number): void {
  const index = state.selected;
  const t = state.score.tracks[index];
  const total = trackTotalBeats(t);
  const at = noteStartAt(t, beat);
  const shape = isDrum(t) ? [0] : chordIntervals(state.chord);
  if (at !== null) {
    // 消す（和音のときは、相手のトラックの、同じ位置から始まる音も消す）
    state.score.tracks[index] = removeNotes(t, [at]);
    if (shape.length > 1) for (const k of companions(index)) state.score.tracks[k] = removeNotes(state.score.tracks[k], [at]);
    state.picked = [];
    edited();
    return;
  }
  const names = shape.map((iv) => midiToName(Math.min(108, midi + iv)));
  state.score.tracks[index] = addNotes(t, [{ start: beat, dur: state.noteLen, note: names[0] }], total);
  if (names.length > 1) {
    const partners = ensureCompanions(index, names.length - 1);
    names.slice(1).forEach((name, k) => {
      const idx = partners[k];
      state.score.tracks[idx] = addNotes(state.score.tracks[idx], [{ start: beat, dur: state.noteLen, note: name }], total);
    });
  }
  edited();
  auditionChord(state.score.tracks[index], names);
}
function auditionChord(track: Track, names: string[]): void {
  for (const n of names) auditionNote(track, n);
}

// 選んだ音の操作
function withPicked(fn: (t: Track, starts: number[]) => { track: Track; starts: number[] } | Track): void {
  if (state.picked.length === 0) return;
  const r = fn(state.score.tracks[state.selected], state.picked);
  if ("track" in r) {
    state.score.tracks[state.selected] = r.track;
    state.picked = r.starts;
  } else {
    state.score.tracks[state.selected] = r;
  }
  edited();
}
let clipboard: RollNote[] = [];
const ops = {
  del: (): void => withPicked((t, s) => {
    const next = removeNotes(t, s);
    state.picked = [];
    return next;
  }),
  move: (dBeat: number, dSemi: number): void => withPicked((t, s) => moveNotes(t, s, dBeat, isDrum(t) ? 0 : dSemi, transpose)),
  copy: (): void => {
    clipboard = copyNotes(state.score.tracks[state.selected], state.picked);
    if (clipboard.length) ui.status.textContent = `${clipboard.length}音をコピーしました。`;
  },
  paste: (at: number): void => {
    if (clipboard.length === 0) return;
    const r = pasteNotes(state.score.tracks[state.selected], clipboard, at);
    state.score.tracks[state.selected] = r.track;
    state.picked = r.starts;
    edited();
  },
  pickedEnd: (): number => {
    const notes = trackToNotes(state.score.tracks[state.selected]).filter((n) => state.picked.includes(n.start));
    return notes.length ? Math.max(...notes.map((n) => n.start + n.dur)) : state.cursor;
  },
  duplicate: (): void => {
    ops.copy();
    ops.paste(ops.pickedEnd());
  },
  length: (dur: number): void => withPicked((t, s) => setNotesLength(t, s, dur)),
  quantize: (strength: number): void => withPicked((t, s) => quantizeNotes(t, s, state.grid, strength)),
  all: (): void => {
    state.picked = trackToNotes(state.score.tracks[state.selected]).map((n) => n.start);
    drawRoll();
  },
};
ui.rollBox.addEventListener("keydown", (ev) => {
  const ctrl = ev.ctrlKey || ev.metaKey;
  const key = ev.key.toLowerCase();
  let handled = true;
  if (key === "delete" || key === "backspace") ops.del();
  else if (key === "q" && !ctrl) ops.quantize(ev.shiftKey ? 0.5 : 1);
  else if (key === "arrowleft") ops.move(-state.grid, 0);
  else if (key === "arrowright") ops.move(state.grid, 0);
  else if (key === "arrowup") ops.move(0, ev.shiftKey ? 12 : 1);
  else if (key === "arrowdown") ops.move(0, ev.shiftKey ? -12 : -1);
  else if (ctrl && key === "c") ops.copy();
  else if (ctrl && key === "v") ops.paste(state.picked.length ? ops.pickedEnd() : state.cursor);
  else if (ctrl && key === "d") ops.duplicate();
  else if (ctrl && key === "a") ops.all();
  else if (key === "escape") {
    state.picked = [];
    drawRoll();
  } else handled = false;
  if (handled) ev.preventDefault();
});
const toolSel = select([["pen", "ペン（足す・消す）"], ["select", "選択（囲む・動かす）"]], "pen");
toolSel.onchange = () => {
  state.tool = toolSel.value as State["tool"];
  drawRoll();
};
const chordSel = select(CHORD_SHAPES.map(([k, l]) => [k, l] as [string, string]), "none");
chordSel.onchange = () => (state.chord = chordSel.value);
function opBtn(label: string, title: string, fn: () => void): HTMLButtonElement {
  const b = h("button", { type: "button", title }, label);
  b.onclick = () => {
    fn();
    ui.rollBox.focus();
  };
  return b;
}
const selTools = h("div", { class: "row", style: "margin-bottom:8px" },
  h("span", { class: "muted" }, "選んだ音:"),
  opBtn("すべて選ぶ", "Ctrl+A", ops.all),
  opBtn("消す", "Delete", ops.del),
  opBtn("←", "左へ（←）", () => ops.move(-state.grid, 0)),
  opBtn("→", "右へ（→）", () => ops.move(state.grid, 0)),
  opBtn("半音↑", "↑", () => ops.move(0, 1)),
  opBtn("半音↓", "↓", () => ops.move(0, -1)),
  opBtn("1オクターブ↑", "Shift+↑", () => ops.move(0, 12)),
  opBtn("1オクターブ↓", "Shift+↓", () => ops.move(0, -12)),
  opBtn("コピー", "Ctrl+C", ops.copy),
  opBtn("貼り付け", "Ctrl+V（選んだ音のすぐ後ろ、または最後にクリックした位置）", () => ops.paste(state.picked.length ? ops.pickedEnd() : state.cursor)),
  opBtn("複製", "Ctrl+D（すぐ後ろにくり返す）", ops.duplicate),
  opBtn("長さをそろえる", "「足す音の長さ」にそろえる", () => ops.length(state.noteLen)),
);
const gridSel = select([["1", "1拍"], ["0.5", "1/2拍"], ["0.25", "1/4拍"]], "0.25");
gridSel.onchange = () => (state.grid = Number(gridSel.value));
const lenSel = select([["0.25", "1/4拍"], ["0.5", "1/2拍"], ["1", "1拍"], ["2", "2拍"], ["4", "4拍"]], "0.5");
lenSel.onchange = () => (state.noteLen = Number(lenSel.value));
const clearBtn = h("button", { type: "button" }, "このトラックを空にする");
clearBtn.onclick = () => {
  const t = state.score.tracks[state.selected];
  state.score.tracks[state.selected] = { ...t, notes: notesToEvents([], trackTotalBeats(t)) };
  drawRoll();
  renderTracks();
  restartSoon();
  save();
};

// ── 保存（このブラウザに自動保存） ──
let warnedBig = false;
function save(): void {
  try {
    window.localStorage.setItem("sunshine-composer", JSON.stringify({ name: state.name, edition: state.edition, score: state.score }));
  } catch {
    // 録音した音は大きいので、ブラウザの自動保存に入りきらないことがある。そのときは録音をのぞいて保存する
    try {
      window.localStorage.setItem("sunshine-composer", JSON.stringify({ name: state.name, edition: state.edition, score: { ...state.score, audioTracks: undefined } }));
      if (!warnedBig) ui.status.textContent = "録音した音は大きいため、自動保存には入りません。「プロジェクトを保存」で残してください。";
      warnedBig = true;
    } catch {
      // 保存できなくても、操作は続けられる
    }
  }
}
function restore(): void {
  try {
    const raw = window.localStorage.getItem("sunshine-composer");
    if (!raw) return;
    const data = JSON.parse(raw) as { name?: string; edition?: State["edition"]; score?: Score };
    if (data.score && data.score.tracks?.length) {
      adoptMixRules(data.score);
      state.score = data.score;
      state.name = data.name ?? state.name;
      nameIn.value = state.name;
      if (data.edition) {
        state.edition = data.edition;
        editionSel.value = data.edition;
      }
    }
  } catch {
    // 読み込めなければ、初期の曲のまま
  }
}

// ── 書き出し（音声: WAV・FLAC・Ogg Opus／データ: MIDI・MusicXML・CSV・プロジェクト） ──
const EXPORTS: [string, string][] = [
  ["wav16", "音声: WAV（16ビット・CDと同じ）"], ["wav24", "音声: WAV（24ビット・高音質）"], ["wav32", "音声: WAV（32ビット小数・編集向け）"],
  ["flac", "音声: FLAC（音質そのまま・小さい）"], ["opus", "音声: Ogg Opus（とても小さい・配信向け）"],
  ["mid", "データ: MIDI（ほかの作曲ソフトへ）"], ["musicxml", "データ: MusicXML（楽譜ソフトへ）"], ["csv", "データ: CSV（音の一覧・表計算ソフトへ）"],
  ["project", "データ: プロジェクト（この作曲ソフトで続きを編集）"],
];
const desktopMp3 = (window as unknown as { sunshineDesktop?: { encodeMp3?(c: Float32Array[], sr: number, kbps: number): Promise<Uint8Array> } }).sunshineDesktop?.encodeMp3;
// MP3 は、デスクトップ版だけ（LAME の部品を別のファイルとして入れているため）
if (desktopMp3) EXPORTS.splice(3, 0, ["mp3", "音声: MP3（256kbps・どこでも再生できる）"]);
const exportSel = select(EXPORTS, "wav16");
const exportBtn = h("button", { class: "primary", type: "button" }, "書き出す");
const safeName = (): string => (state.name || "song").replace(/[\\/:*?"<>|]+/g, "_");
async function renderAudio(sampleRate: number): Promise<AudioBuffer> {
  if (!soundfontCopy) throw new Error("録音音源を読み込めていません");
  return renderScoreOffline({ ...effectiveScore(), loop: false }, { soundfont: soundfontCopy, overlays: overlayBuffers(effectiveScore()), processorUrl, edition: state.edition, nam: namHost, sampleRate });
}
async function encodeOpus(buffer: AudioBuffer): Promise<Uint8Array> {
  const Encoder = (globalThis as unknown as { AudioEncoder?: typeof AudioEncoder }).AudioEncoder;
  if (!Encoder) throw new Error("このブラウザでは Opus を作れません（Chrome・Edge・デスクトップ版で使えます）");
  const packets: OpusPacket[] = [];
  let failure: Error | null = null;
  const encoder = new Encoder({
    output: (chunk) => {
      const data = new Uint8Array(chunk.byteLength);
      chunk.copyTo(data);
      packets.push({ data, samples: Math.round(((chunk.duration ?? 20000) * 48000) / 1e6) });
    },
    error: (e) => (failure = e as Error),
  });
  encoder.configure({ codec: "opus", sampleRate: 48000, numberOfChannels: 2, bitrate: 192000 });
  const frames = buffer.length;
  const step = 48000;
  for (let at = 0; at < frames; at += step) {
    const n = Math.min(step, frames - at);
    const planar = new Float32Array(n * 2);
    planar.set(buffer.getChannelData(0).subarray(at, at + n), 0);
    planar.set(buffer.getChannelData(1).subarray(at, at + n), n);
    const data = new AudioData({ format: "f32-planar", sampleRate: 48000, numberOfFrames: n, numberOfChannels: 2, timestamp: Math.round((at * 1e6) / 48000), data: planar });
    encoder.encode(data);
    data.close();
  }
  await encoder.flush();
  encoder.close();
  if (failure) throw failure;
  return muxOggOpus(packets, { channels: 2, preSkip: 312, inputSampleRate: 48000, totalSamples: frames, title: state.name });
}
async function doExport(kind: string): Promise<void> {
  const started = performance.now();
  const name = safeName();
  if (kind === "mid") return download(`${name}.mid`, scoreToMidi(effectiveScore()) as BlobPart, "audio/midi");
  if (kind === "musicxml") return download(`${name}.musicxml`, scoreToMusicXml(state.score, state.name), "application/vnd.recordare.musicxml+xml");
  if (kind === "csv") return download(`${name}.csv`, "﻿" + scoreToCsv(state.score), "text/csv");
  if (kind === "project") return exportProject();
  ui.status.textContent = "音を作っています…";
  const buffer = await renderAudio(kind === "opus" ? 48000 : 44100);
  const channels = [buffer.getChannelData(0), buffer.getChannelData(1)];
  normalizeLoudness(channels, buffer.sampleRate);
  if (kind.startsWith("wav")) download(`${name}.wav`, encodeWav(channels, buffer.sampleRate, 0, undefined, Number(kind.slice(3)) as WavBits) as BlobPart, "audio/wav");
  else if (kind === "flac") download(`${name}.flac`, encodeFlac(channels, buffer.sampleRate) as BlobPart, "audio/flac");
  else if (kind === "opus") download(`${name}.opus`, (await encodeOpus(buffer)) as BlobPart, "audio/ogg");
  else if (kind === "mp3" && desktopMp3) download(`${name}.mp3`, (await desktopMp3(channels.map((c) => new Float32Array(c)), buffer.sampleRate, 256)) as BlobPart, "audio/mpeg");
  ui.status.textContent = `書き出しました（${mmss(buffer.duration)}の曲を${((performance.now() - started) / 1000).toFixed(1)}秒で作成）。`;
}
exportBtn.onclick = () => {
  if (exportBtn.disabled) return;
  exportBtn.disabled = true;
  void doExport(exportSel.value)
    .catch((e: unknown) => (ui.status.textContent = `書き出せませんでした: ${(e as Error).message}`))
    .finally(() => (exportBtn.disabled = false));
};

// ── 曲を開く・1から作る ──
const openSongSel = h("select", { style: "max-width:320px" });
{
  const groups = new Map<string, HTMLOptGroupElement>();
  for (const e of allEntries()) {
    let g = groups.get(e.group);
    if (!g) {
      g = h("optgroup", { label: e.group });
      groups.set(e.group, g);
      openSongSel.append(g);
    }
    g.append(h("option", { value: e.id }, `${e.title}（${e.scene}）`));
  }
}
const openEditionSel = select([["modern", "現代的"], ["ps2", "PS2世代"], ["real", "実楽器"]], "real");
const openSongBtn = h("button", { type: "button" }, "この曲を開く");
openSongBtn.onclick = () => {
  const e = allEntries().find((x) => x.id === openSongSel.value);
  if (!e) return;
  // 元の曲を開き、サウンドの版は「サウンド」の切り替えで鳴らす（手直しは元の曲に対して行う）
  state.edition = openEditionSel.value as State["edition"];
  editionSel.value = state.edition;
  loadScore(structuredClone(getTrack(e.id)), e.title);
  ui.status.textContent = `ゲームの曲「${e.title}」を開きました。自由に手直しして、保存・書き出しできます（ゲームの元の曲は変わりません）。`;
};
const sigNum = h("input", { type: "number", min: "1", max: "32", value: "4", style: "width:64px" });
const sigDen = select(DENOMINATORS.map((d) => [String(d), String(d)] as [string, string]), "4");
const blankBpm = h("input", { type: "number", min: "20", max: "300", value: "120" });
const blankBars = h("input", { type: "number", min: "1", max: "512", value: "16" });
const blankTpl = select(BLANK_TEMPLATES.map(([k, l]) => [k, l] as [string, string]), "band");
const blankBtn = h("button", { class: "primary", type: "button" }, "1から作る（空の曲）");
const sigOf = (): { num: number; den: number } => ({ num: Math.max(1, Math.min(32, Math.round(Number(sigNum.value) || 4))), den: Number(sigDen.value) });
blankBtn.onclick = () => {
  const score = createBlankScore({ bpm: Number(blankBpm.value) || 120, sig: sigOf(), bars: Number(blankBars.value) || 16, template: blankTpl.value as BlankTemplate });
  loadScore(score, nameIn.value || "新しい曲");
  ui.status.textContent = `空の曲を作りました（${sigOf().num}/${sigOf().den}拍子・${blankBars.value}小節）。ペンでクリックするか、MIDIキーボードで弾いて入れてください。`;
};
const applySigBtn = h("button", { type: "button" }, "今の曲の拍子・テンポにする");
applySigBtn.onclick = () => {
  state.score.timeSig = sigOf();
  state.score.tempoBpm = Math.max(20, Math.min(300, Number(blankBpm.value) || state.score.tempoBpm));
  renderAll();
  restartSoon();
  save();
};
const openFileBtn = h("button", { type: "button" }, "ファイルを開く（プロジェクト・MIDI・AIソング・アンプ定義）");
openFileBtn.onclick = () => fileIn.click();

// ── MIDIキーボード（ステップ入力・リアルタイム録音） ──
const midiDevSel = h("select", {}, h("option", { value: "" }, "（つないでください）"));
const midiConnectBtn = h("button", { type: "button" }, "MIDIキーボードをつなぐ");
const midiModeSel = select([["off", "入力しない（音だけ鳴らす）"], ["step", "ステップ入力（止めたまま1音ずつ）"], ["rec", "リアルタイム録音（再生しながら弾く）"]], "step");
const midiInfo = h("div", { class: "muted", style: "margin-top:6px" }, "USBのMIDIキーボードをつないで「つなぐ」を押してください。和音で弾くと、すぐ下の同じ楽器のトラックに分けて入ります。");
let midiAccess: MIDIAccess | null = null;
let midiInput: MIDIInput | null = null;
const held = new Map<number, { start: number; track: number; vel: number }>();
let stepPlaced = 0;
function beatNow(): number {
  const total = trackTotalBeats(state.score.tracks[0]);
  const b = (engine.getBgmPositionSec() * state.score.tempoBpm) / 60;
  return ((b % total) + total) % total;
}
const quant = (b: number): number => Math.round(b / state.grid) * state.grid;
function voiceTrack(voice: number): number {
  if (voice === 0) return state.selected;
  return ensureCompanions(state.selected, voice)[voice - 1];
}
function onMidiNote(on: boolean, pitch: number, vel: number): void {
  const t = state.score.tracks[state.selected];
  const noteName = midiToName(Math.max(12, Math.min(108, pitch)));
  if (on) auditionNote(t, noteName);
  const mode = midiModeSel.value;
  if (mode === "off") return;
  const total = trackTotalBeats(t);
  if (on) {
    const voice = held.size;
    if (mode === "rec") {
      if (!state.playing || state.paused) {
        midiInfo.textContent = "リアルタイム録音は、▶ で再生しながら弾いてください。";
        return;
      }
      held.set(pitch, { start: quant(beatNow()), track: voiceTrack(voice), vel });
    } else {
      const track = voiceTrack(voice);
      const target = state.score.tracks[track];
      state.score.tracks[track] = addNotes(target, [{ start: state.cursor, dur: Math.min(state.noteLen, total - state.cursor), note: noteName, velocity: Math.round((vel / 100) * 100) / 100 }], total);
      held.set(pitch, { start: state.cursor, track, vel });
      stepPlaced++;
      drawRoll();
    }
    return;
  }
  const h0 = held.get(pitch);
  held.delete(pitch);
  if (!h0) return;
  if (mode === "rec") {
    let end = quant(beatNow());
    if (end <= h0.start) end = end + total <= h0.start + total ? h0.start + state.grid : end + total;
    const dur = Math.max(state.grid, Math.min(end - h0.start, total - h0.start));
    const target = state.score.tracks[h0.track];
    state.score.tracks[h0.track] = addNotes(target, [{ start: h0.start, dur, note: noteName, velocity: Math.round((h0.vel / 100) * 100) / 100 }], trackTotalBeats(target));
    drawRoll();
    renderTracks();
    save();
  } else if (held.size === 0 && stepPlaced > 0) {
    // 和音の鍵盤がすべて離れたら、次の位置へ進む
    state.cursor = Math.min(total - state.grid, state.cursor + state.noteLen);
    stepPlaced = 0;
    drawRoll();
    renderTracks();
    save();
    midiInfo.textContent = `次の入力位置: ${Math.floor(state.cursor / barBeats(timeSignatureOf(state.score))) + 1}小節目（${state.cursor}拍）。ピアノロールをクリックすると、そこから入れられます。`;
  }
}
function attachMidi(id: string): void {
  if (midiInput) midiInput.onmidimessage = null;
  midiInput = midiAccess ? ([...midiAccess.inputs.values()].find((x) => x.id === id) ?? null) : null;
  if (!midiInput) return;
  midiInput.onmidimessage = (ev) => {
    const d = ev.data;
    if (!d || d.length < 3) return;
    const kind = d[0] & 0xf0;
    if (kind === 0x90 && d[2] > 0) onMidiNote(true, d[1], d[2]);
    else if (kind === 0x80 || (kind === 0x90 && d[2] === 0)) onMidiNote(false, d[1], 0);
  };
  midiInfo.textContent = `「${midiInput.name ?? "MIDIキーボード"}」につなぎました。`;
}
function listMidi(): void {
  if (!midiAccess) return;
  const inputs = [...midiAccess.inputs.values()];
  midiDevSel.replaceChildren(...(inputs.length ? inputs.map((x) => h("option", { value: x.id }, x.name ?? x.id)) : [h("option", { value: "" }, "（見つかりません）")]));
  if (inputs.length) attachMidi(inputs[0].id);
}
midiConnectBtn.onclick = () => {
  if (!("requestMIDIAccess" in navigator)) {
    midiInfo.textContent = "このブラウザでは MIDIキーボードを使えません（Chrome・Edge・デスクトップ版で使えます）。";
    return;
  }
  void navigator.requestMIDIAccess({ sysex: false }).then((access) => {
    midiAccess = access;
    access.onstatechange = listMidi;
    listMidi();
  }).catch(() => (midiInfo.textContent = "MIDIキーボードを使う許可がもらえませんでした。"));
};
midiDevSel.onchange = () => attachMidi(midiDevSel.value);
// 画面のテストや、Claude Code から確かめるための入口
(window as unknown as { __midiTest: unknown }).__midiTest = { note: onMidiNote, setMode: (m: string) => (midiModeSel.value = m) };

// ── 追加したアンプ（アンプ定義ファイル） ──
/** 使えるアンプ定義の一覧（見本・デスクトップ版の追加フォルダ・読み込んだもの）。 */
const ampLibrary = new Map<string, AmpPluginDef>();
declare const __AMP_SAMPLES__: AmpPluginDef[];
for (const d of typeof __AMP_SAMPLES__ === "object" ? __AMP_SAMPLES__ : []) ampLibrary.set(d.id, d);
function addAmpPlugin(data: unknown, announce: boolean): AmpPluginDef | null {
  try {
    const def = validateAmpPlugin(data);
    if (hasCode(def) && announce && !window.confirm(`アンプ「${def.label}」は、プログラム（音の処理）を含みます。信頼できる配布元のものだけ使ってください。読み込みますか？`)) return null;
    ampLibrary.set(def.id, def);
    if (announce) ui.status.textContent = `アンプ「${def.label}」を追加しました。「音づくり」で「追加したアンプ」を選ぶと使えます。`;
    renderAmp();
    return def;
  } catch (e) {
    ui.status.textContent = `アンプ定義を読み込めませんでした:\n${(e as Error).message}`;
    return null;
  }
}

/** パート別の描き出しで取っておく音（stemKey → 左右）。楽器ごとの点検で使う */
const lastStems = new Map<string, [Float32Array, Float32Array]>();
let lastStemRate = 44100;
// Claude Code の song.mjs（--wav）から、曲をWAVにするための入口
(window as unknown as { __composer: unknown }).__composer = {
  /**
   * 画面のつまみが、鳴らす曲にどう届くかを見る（画面のテスト用。何も変えない）。
   * 版（実楽器版など）をかけた曲（ミュート・ソロは入れない）について、トラックごとのチャンネルと、チャンネルごとのエフェクター（音量の増幅は type "boost"）を返す。
   * groups＝画面が出している「音量（dB）」のまとまり、fresh＝おぼえを使わずに数え直したまとまり（同じはず）。
   */
  mixInfo(): { trackChannels: number[]; fx: Record<number, unknown[]>; groups: MixGroup[]; fresh: MixGroup[]; mixRules: number | undefined; layerOf: Record<number, number>; synthGainDb: Record<number, number>; change: { sends: number; layers: number } } {
    const info = scoreToMidiInfo(editedScore());
    // mixRules＝曲に書いてあるミキサーの決まり。layerOf＝重ねの音のチャンネル → 元のチャンネル。synthGainDb＝シンセの中でもかける音量（dB）。change＝新しい決まりを入れたら音が変わる所の数
    return { trackChannels: info.trackChannels.slice(0, state.score.tracks.length), fx: info.fx, groups: mixGroups(), fresh: mixGroupsOf(editedScore(), state.score.tracks.length), mixRules: state.score.mixRules, layerOf: info.layerOf, synthGainDb: info.synthGainDb, change: mixRulesChange(editedScore()) };
  },
  /** その場で鳴らすエンジン（再生ボタン）が、録音音源で鳴らせるようになったか（画面のテスト用。何も変えない）。 */
  liveReady(): boolean {
    return engine.isSampledReady();
  },
  /** 録音音源を切りかえる（"game" か "gu"）。WAVの書き出し（song.mjs --soundfont）が使う。 */
  /** ベース・ドラムの追加の音源を切りかえる（bass: "std"|"finger"|"pick"、drums: "std"|"muldjord"）。 */
  async setOverlays(bass: string, drums: string, guitar = "std", orchestra = "std", piano = "std"): Promise<void> {
    await applyOverlay("bass", bass in BASS_FONTS ? bass : "std");
    await applyOverlay("drums", drums in DRUM_FONTS ? drums : "std");
    await applyOverlay("guitar", guitar in GUITAR_FONTS ? guitar : "std");
    await applyOverlay("orchestra", orchestra in ORCH_FONTS ? orchestra : "std");
    await applyOverlay("piano", piano in PIANO_FONTS ? piano : "std");
    bassSel.value = bassId; drumsSel.value = drumsId; guitarSel.value = guitarId; orchSel.value = orchId; pianoSel.value = pianoId;
  },
  async setSoundfont(id: string): Promise<void> { await applySoundfont(id === "gu" ? "gu" : "game"); soundfontSel.value = soundfontId; },
  /** `raw: true`: ピークをそろえずに書き出す（ゲーム内の実際の大きさを測るとき。`tools/audio-check/render-catalog.mjs --raw`）。 */
  async renderWav(score: Score, edition: State["edition"], opts?: { raw?: boolean; sampleRate?: number }): Promise<string> {
    if (!soundfontCopy) throw new Error("録音音源を読み込めていません");
    // 同梱のNAMモデルは、曲のファイルには入れず、書き出すときにだけ渡す（effectiveScore と同じ）
    const usedNam = new Set(localNamFallback(score).tracks.map((t) => t.amp?.model).filter((m): m is string => !!m && m in BUILTIN_NAM));
    if (usedNam.size) score = { ...score, namModels: { ...(score.namModels ?? {}), ...Object.fromEntries([...usedNam].map((k) => [k, BUILTIN_NAM[k].json])) } };
    const edited = edition === "ps2" ? ps2Edition(score) : edition === "real" ? realEdition(score) : score;
    // 2026-11-07: 同梱の NAM モデルは 48kHz で学習されている。44.1kHz で動かすとアンプの特性がずれるので、試しに 48kHz で書き出せるようにする（既定は今までどおり 44.1kHz）
    const buffer = await renderScoreOffline({ ...edited, loop: false }, { soundfont: soundfontCopy, overlays: overlayBuffers(edited), processorUrl, edition, nam: namHost, ...(opts?.sampleRate ? { sampleRate: opts.sampleRate } : {}) });
    const channels = [buffer.getChannelData(0), buffer.getChannelData(1)];
    if (!opts?.raw) normalizeLoudness(channels, buffer.sampleRate);
    const bytes = encodeWav(channels, buffer.sampleRate);
    let bin = "";
    for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
    return btoa(bin);
  },
  /**
   * 自動ミックスの解析用: 1 回の描き出しで、全体の音（bus）と、パートごとの音（stemKey を付けたトラックのチャンネルごと）を取り出して測る。
   * 戻り値: 全体の WAV（base64、renderWav と同じ大きさ合わせ済み）と、stemKey ごとの測定結果（tools/composer/automix.mjs が使う）。
   * パートの音は、アンプ・エフェクターのあと、全体の仕上げ段（EQ・圧縮・残響）の前。MIDI の残響の送り（reverb）は含まない。
   * 同じ stemKey が複数のチャンネル（本体＋重ねの音）に分かれたときは、足し合わせて測る。
   */
  /** renderStems（keepStems: true）で取っておいたパートの音を WAV（base64）で返す（楽器ごとの点検 inspect.mjs が使う）。 */
  stemWav(key: string): string | null {
    const st = lastStems.get(key);
    if (!st) return null;
    const bytes = encodeWav(st, lastStemRate);
    let bin = "";
    for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
    return btoa(bin);
  },
  async renderStems(score: Score, edition: State["edition"], opts?: { windowSec?: number; wantBus?: boolean; fixedGainDb?: number; keepStems?: boolean }): Promise<{ busWav: string | null; gainDb: number; seconds: number; channelsOf: Record<string, number[]>; analyses: Record<string, Analysis>; sampleRate: number }> {
    if (!soundfontCopy) throw new Error("録音音源を読み込めていません");
    const usedNam = new Set(localNamFallback(score).tracks.map((t) => t.amp?.model).filter((m): m is string => !!m && m in BUILTIN_NAM));
    if (usedNam.size) score = { ...score, namModels: { ...(score.namModels ?? {}), ...Object.fromEntries([...usedNam].map((k) => [k, BUILTIN_NAM[k].json])) } };
    const edited = edition === "ps2" ? ps2Edition(score) : edition === "real" ? realEdition(score) : score;
    const info = scoreToMidiInfo({ ...edited, loop: false });
    const taps = [...new Set(Object.values(info.stemChannels).flat())].sort((a, b) => a - b);
    if (taps.length > 15) throw new Error(`パートが使うチャンネルが ${taps.length} 個あり、15 を超えています（パート別に分けて測れません）`);
    const buffer = await renderScoreOffline({ ...edited, loop: false }, { soundfont: soundfontCopy, overlays: overlayBuffers(edited), processorUrl, edition, nam: namHost, stemChannels: taps });
    const bus = [buffer.getChannelData(0), buffer.getChannelData(1)];
    // 全体の大きさ合わせ（renderWav と同じ）。別の描き出し（ドラムだけ等）の音を同じ尺度で測るときは、fixedGainDb でその倍率をそのまま使う
    const gainDb = opts?.fixedGainDb !== undefined ? opts.fixedGainDb : normalizeLoudness(bus, buffer.sampleRate).gainDb;
    if (opts?.fixedGainDb !== undefined) { const kk = Math.pow(10, gainDb / 20); for (const c of bus) for (let j = 0; j < c.length; j++) c[j] *= kk; }
    const k = Math.pow(10, gainDb / 20);
    const analyses: Record<string, Analysis> = {};
    const cache = new Map<string, Analysis>();
    lastStems.clear(); lastStemRate = buffer.sampleRate;
    for (const [key, chans] of Object.entries(info.stemChannels)) {
      const id = chans.join(",");
      let a = cache.get(id);
      if (!a) {
        const n = buffer.length;
        const l = new Float32Array(n), r = new Float32Array(n);
        for (const ch of chans) {
          const i = taps.indexOf(ch);
          const sl = buffer.getChannelData(2 + 2 * i), sr = buffer.getChannelData(3 + 2 * i);
          for (let j = 0; j < n; j++) { l[j] += sl[j] * k; r[j] += sr[j] * k; }
        }
        a = analyzeChannels(l, r, buffer.sampleRate, { windowSec: opts?.windowSec ?? 0.25 });
        cache.set(id, a);
        if (opts?.keepStems) lastStems.set(key, [l, r]);
      }
      analyses[key] = a;
    }
    let busWav: string | null = null;
    if (opts?.wantBus !== false) {
      const bytes = encodeWav(bus, buffer.sampleRate);
      let bin = "";
      for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
      busWav = btoa(bin);
    }
    return { busWav, gainDb, seconds: buffer.duration, channelsOf: info.stemChannels, analyses, sampleRate: buffer.sampleRate };
  },
};

// ── ゲームの曲として登録（書き出したファイルを src/audio/songs/ に置くと、ゲームの曲一覧に入る） ──
const gameIdIn = h("input", { type: "text", value: "my-song", placeholder: "英小文字・数字・-" });
const gameSceneIn = h("input", { type: "text", value: "", placeholder: "どの場面の曲か（例: 新しい町）" });
const gameBtn = h("button", { type: "button" }, "ゲームの曲として登録用ファイルを書き出す");
gameBtn.onclick = () => {
  const id = gameIdIn.value.trim();
  if (!/^[a-z0-9][a-z0-9-]*$/.test(id)) {
    ui.status.textContent = "曲のIDは、英小文字・数字・「-」だけにしてください。";
    return;
  }
  download(`${id}.sunshine-song.json`, JSON.stringify({ format: "sunshine-game-song", version: 1, id, title: state.name, scene: gameSceneIn.value.trim(), score: state.score }), "application/json");
  ui.status.textContent = `${id}.sunshine-song.json を書き出しました。リポジトリの src/audio/songs/ に置くと、ゲームの曲一覧に入ります。`;
};

// ── 新しい曲（コード進行から、バンドの伴奏を作る） ──
const nsChords = h("input", { type: "text", value: "Am F C G", style: "min-width:180px" });
const nsBpm = h("input", { type: "number", min: "50", max: "240", value: "110" });
const nsBeats = select([["4", "4拍子"], ["3", "3拍子"], ["6", "6拍子"], ["7", "7拍子"]], "4");
const nsBars = select([["1", "1小節"], ["2", "2小節"]], "1");
const nsRepeat = select([["2", "2回"], ["4", "4回"], ["6", "6回"], ["8", "8回"]], "4");
const nsFeel = select([["rock", "ロック"], ["pop", "ポップ"], ["jpop", "J-POP（クリーンのアルペジオ・イントロから段階的に）"], ["ballad", "バラード"], ["dance", "ダンス（きれい・現代的）"], ["vocaloid", "ボカロ風バック（歌なし・高速）"], ["funk", "ファンク"], ["reggae", "レゲエ"], ["bossa", "ボサノバ"], ["jazz", "ジャズ（ウォーキングベース）"], ["shuffle", "ブルース・シャッフル"], ["metal", "メタル（ツーバス）"], ["disco", "ディスコ"], ["hiphop", "ヒップホップ"], ["trap", "トラップ（808）"], ["dnb", "ドラムンベース"], ["halftime", "ダブステップ（ハーフタイム）"]], "rock");
const nsLead = select(INSTRUMENTS.filter(([k]) => !DRUMS.has(k)).map(([k, l]) => [k, l] as [string, string]), "leadGuitar");
const nsBtn = h("button", { class: "primary", type: "button" }, "この進行で新しい曲を作る");
nsBtn.onclick = () => {
  try {
    const score = buildNewSong({ bpm: Number(nsBpm.value) || 110, beats: Number(nsBeats.value), chords: nsChords.value, barsPerChord: Number(nsBars.value), repeats: Number(nsRepeat.value), feel: nsFeel.value as NewSongFeel, leadInstrument: nsLead.value as Instrument });
    loadScore(score, nameIn.value || "新しい曲");
    state.selected = score.tracks.length - 1;
    renderAll();
  } catch (e) {
    ui.status.textContent = (e as Error).message;
  }
};

// ── 音づくり（トラックごとのアンプ・NAM） ──
const ampBox = h("div", {});
// ── ミキサー（音を足して、つまみ（1〜1000）で調整する） ──
const mixBox = h("div", { class: "mix" });
/**
 * 「足せる音」。ボタンを押すと、その音のつまみが出る。もう一度押すと外れて、元にもどる。目盛りと名前は src/audio/fx-knobs.ts の TRACK_KNOBS。
 * 2026-12-23: 「音量の上乗せ」（gainDb）は、ここから外して、いつも出ている「音量（dB）」のつまみにした。
 */
interface MixItem { key: "drive" | "tone" | "level" | "reverb" | "human"; knob: KnobSpec; get: (t: Track) => number | undefined; set: (t: Track, v: number | undefined) => void }
const withAmp = (t: Track, f: (a: AmpSetting) => AmpSetting): void => {
  const next = f(t.amp ?? { type: "auto" });
  t.amp = next.type === "auto" && next.drive === undefined && next.tone === undefined && next.level === undefined ? undefined : next;
};
const MIX_ITEMS: MixItem[] = [
  { key: "drive", knob: TRACK_KNOBS.drive, get: (t) => t.amp?.drive, set: (t, v) => withAmp(t, (a) => ({ ...a, drive: v })) },
  { key: "tone", knob: TRACK_KNOBS.tone, get: (t) => t.amp?.tone, set: (t, v) => withAmp(t, (a) => ({ ...a, tone: v })) },
  { key: "level", knob: TRACK_KNOBS.level, get: (t) => t.amp?.level, set: (t, v) => withAmp(t, (a) => ({ ...a, level: v })) },
  { key: "reverb", knob: TRACK_KNOBS.reverb, get: (t) => t.reverb, set: (t, v) => { t.reverb = v; } },
  { key: "human", knob: TRACK_KNOBS.human, get: (t) => t.human, set: (t, v) => { t.human = v; } },
];
/**
 * つまみ1つ（1〜1000。tools/composer/knob.ts）。spec＝目盛り・名前・単位、value＝いまの値、
 * on＝回したとき（reset＝true は、ダブルクリックで元の値にもどしたとき）。label を書くと、名前だけ差しかえる。
 * 2026-12-23: 上下の棒（刻みが 20〜50 段しかなかった）を、1000 段のつまみに替えた。
 */
function knobOf(spec: Omit<KnobSpec, "def"> & { def?: number }, value: number, on: (v: number, reset: boolean) => void, label = spec.label): KnobHandle {
  return createKnob({ label, hint: spec.hint, scale: spec, value, def: spec.def, unit: spec.unit, plus: spec.plus, onInput: (v, info) => on(v, info.reset) });
}
/** ミキサーと「音づくり」の両方に出る、アンプのつまみ（歪み・明るさ・出力）。片方を回したら、もう片方も合わせる。 */
const mixAmpKnobs = new Map<string, KnobHandle>();
const ampPanelKnobs = new Map<string, KnobHandle>();
function renderFx(t: Track): void {
  const fxBtns = h("div", { class: "row" });
  const groups = h("div", {});
  const list = t.fx ?? [];
  const changed = (): void => { restartSoon(); save(); };
  for (const type of FX_TYPES) {
    const idx = list.findIndex((f) => f.type === type);
    const on = idx >= 0;
    const b = h("button", { type: "button", class: on ? "on" : "", title: FX_INFO[type].use }, `${on ? "✓ " : "＋ "}${FX_INFO[type].label}`);
    b.onclick = () => {
      // 同じ通り道のトラックでは、エフェクターを持つトラックが音量（dB）の書き手になる（src/audio/mix-groups.ts）。
      // 足す・外すで書き手が変わっても、いまの音量がそのまま残るように、変える前の値を読んで、変えたあとに書き直す
      const group = mixGroupOf(state.score.tracks.indexOf(t));
      const db = groupGainDb(state.score.tracks, group);
      if (on) t.fx = list.filter((f) => f.type !== type);
      else t.fx = [...list, { type, mix: FX_INFO[type].mix }];
      if (t.fx.length === 0) t.fx = undefined;
      setGroupGainDb(state.score.tracks, group, db);
      restartSoon();
      save();
      renderMix();
    };
    fxBtns.append(b);
    if (on) {
      // このエフェクターのつまみを全部出す（「量」＋ src/audio/fx-knobs.ts の一覧）。書いていない値は、エンジンの既定の値で出す
      const spec = list[idx];
      const values = spec as unknown as Record<string, number | undefined>;
      const strips = h("div", { class: "strips" });
      strips.append(knobOf({ ...FX_MIX_KNOB, def: FX_INFO[type].mix }, spec.mix ?? FX_INFO[type].mix, (v) => { spec.mix = v; changed(); }).el);
      for (const k of FX_KNOBS[type] ?? []) {
        strips.append(knobOf(k, values[k.key] ?? k.def, (v, reset) => {
          // 元の値にもどしたとき・「0＝使わない」の 0 は、値を書かない（エンジンの既定になる）
          values[k.key] = reset || (k.zeroOff && v === 0) ? undefined : v;
          changed();
        }).el);
      }
      groups.append(h("div", { class: "fxgroup" }, h("div", { class: "fxname", title: FX_INFO[type].use }, FX_INFO[type].label), strips));
    }
  }
  mixBox.append(h("div", { class: "muted", style: "margin-top:10px" }, "エフェクター（アンプのあとに、押した順につながります。押すと、そのエフェクターのつまみが全部出ます）"), fxBtns, groups);
}
/** ミキサーの「音量（dB）」の列。通り道（MIDI チャンネル）ごとに1つ。左右の位置などでまとまりが変わったら、ここだけ描き直す。 */
const gainRow = h("div", { class: "strips mix-gain" });
function renderGainRow(): void {
  gainRow.replaceChildren();
  groupGainKnobs.clear();
  const groups = mixGroups();
  gainUiSig = JSON.stringify(groups);
  for (const g of groups) {
    const head = g.tracks[0];
    const k: KnobHandle = knobOf({ ...TRACK_KNOBS.gain, hint: `${TRACK_KNOBS.gain.hint}${mixGroupNote(g)}` }, groupGainDb(state.score.tracks, g), (v) => setTrackGain(head, v, k), mixGroupLabel(g));
    if (g.tracks.includes(state.selected)) k.el.classList.add("sel");
    groupGainKnobs.set(head, k);
    gainRow.append(k.el);
  }
  // トラック一覧の横棒も、いまのまとまりの値に合わせる（まとまりが変わると、同じトラックでも、エンジンが使う値が変わることがある）
  for (const [i, b] of trackGainBars) b.set(groupGainDb(state.score.tracks, mixGroupOf(i)));
}
/** 「弾く強さ」（Track.volume）の値の文字。頭打ちの値から上は、そう書く（それより上へ回しても、音は変わらない）。 */
function strengthText(v: number, scale: KnobScale, ceiling: number): string {
  return `${formatKnobValue(v, scale)}${v >= ceiling - 1e-9 ? " 頭打ち" : ""}`;
}
/**
 * いまの曲に新しい決まりを入れたら、音が変わる所の数。曲の設定が変わったときだけ、数え直す（音量のつまみをなぞっている間、動かすたびに数えると重いので）。
 * 数は、音量が「0dB か、そうでないか」で決まり、何 dB かでは変わらない。だから、見分けの文字には、音量を「ある・なし」だけで入れる。
 */
let mixRulesMemo: { sig: string; change: { sends: number; layers: number } } | null = null;
function mixRulesChangeNow(): { sends: number; layers: number } {
  const sc = state.score;
  const top = Object.entries(sc).filter(([key, v]) => key !== "tracks" && (v === null || typeof v !== "object"));
  // トラックは、音符以外の全部（音量は、ある・なしだけ）と、「音符があるか」（ドラムは、鳴らすトラックがあるかで数が変わる）
  const tracks = sc.tracks.map((tr) => JSON.stringify(tr, (key, v) => (key === "notes" ? undefined : key === "gainDb" ? (v ? 1 : 0) : v)) + (tr.notes.some((nt) => nt.note !== REST) ? "+" : "-"));
  const sig = JSON.stringify([state.edition, top, tracks]);
  if (mixRulesMemo?.sig !== sig) {
    let change = { sends: 0, layers: 0 };
    try {
      change = mixRulesChange(editedScore());
    } catch {
      // 数えられない曲は、0 のまま
    }
    mixRulesMemo = { sig, change };
  }
  return mixRulesMemo.change;
}
/**
 * ミキサーの決まりのスイッチ（Score.mixRules。2026-12-24、人間「直して」）。
 * 入れると: 音量（dB）が、そのパートの残響・コーラスにも効く。ベース・キーボード・パッドの「重ねの音」にも、音量とエフェクターが効く。
 * 前に作った曲は、前の決まりで大きさと残響を決めてあるので、外したまま開く（入れると、いまの音が変わる所の数を出す）。
 * 外したときは 1 と書く（何も書いていない曲は、開いたときに、音が変わらなければ自動で入るため）。
 */
const mixRulesBox = h("input", { type: "checkbox" });
const mixRulesNote = h("span", {});
const mixRulesLabel = h("label", { class: "muted mix-rules", style: "display:flex;gap:8px;align-items:flex-start;margin-top:8px" }, mixRulesBox, h("span", {}, h("b", {}, "音量を動かしたら、残響も一緒に動かす"), "　", mixRulesNote));
mixRulesBox.onchange = () => {
  state.score.mixRules = mixRulesBox.checked ? 2 : 1;
  refreshMixRules();
  restartSoon();
  save();
};
/** スイッチの入り・外れと、横の説明を、いまの曲に合わせる（音量のつまみを回したときにも呼ぶ。説明の中の数が変わるため）。 */
function refreshMixRules(): void {
  const on = (state.score.mixRules ?? 1) >= 2;
  mixRulesBox.checked = on;
  const c = mixRulesChangeNow();
  const differs = c.sends > 0 || c.layers > 0;
  // 入れたとき・外したときに、いまの音が変わる所（音量を動かしてある通り道の残響と、エフェクター・音量を通るようになる重ねの音）
  const where = `音量を動かしてある ${c.sends} か所で、残響の量が変わります${c.layers ? `。重ねの音 ${c.layers} つにも、音量とエフェクターが効くようになります` : ""}`;
  mixRulesNote.textContent = on
    ? `入っています。音量を下げると、そのパートの残響も同じだけ下がります。${differs ? `外すと、前の決まりにもどります（${where}）。` : ""}`
    : differs
      ? `入っていません（前の決まり: 音量を下げても、残響は残ります）。入れると、${where}。前の決まりで仕上げた曲は、入れないままがおすすめです。`
      : "入っていません。入れても、いまの音は変わりません。";
}
function renderMix(): void {
  mixBox.replaceChildren();
  mixAmpKnobs.clear();
  selPanKnob = null;
  const t = state.score.tracks[state.selected];
  mixBox.append(h("div", { class: "muted" }, "つまみは 1〜1000。なぞって回す（上か右で上がる。Shift を押しながらだと細かく）・＋／−で1ずつ（押しつづけると続けて動く）・数字を打つ。ダブルクリック（スマホは2回タップ）で元の値。"));
  // 音量（dB）: 本当に音の大きさが変わるつまみ。500＝そのまま（0dB）
  renderGainRow();
  mixBox.append(h("div", { class: "muted", style: "margin-top:8px" }, "音量（dB。500＝そのまま。左へ回すと小さく、右へ回すと大きく。楽器と左右の位置が同じトラック・ドラムは、まとめて1つ）"), gainRow);
  refreshMixRules();
  mixBox.append(mixRulesLabel);
  // 弾く強さ: 音符を弾く強さ（Track.volume）。強いほど大きく、音色も少し硬くなる。0.2〜0.25 で頭打ち・0 でも消えない
  const all = h("div", { class: "strips mix-strength" });
  state.score.tracks.forEach((tr, i) => {
    const scale = volumeScale(tr.volume);
    const ceiling = volumeCeiling(tr.instrument);
    const k = createKnob({
      label: `${i + 1}. ${instLabel(tr.instrument)}`,
      hint: `音符を弾く強さ。強いほど大きく、音色も少し硬くなる。${formatKnobValue(ceiling, scale)} で頭打ち（それより上は変わらない）。0 でも音は消えない（消すのは M ボタン）`,
      scale, value: tr.volume, format: (v) => strengthText(v, scale, ceiling),
      onInput: (v) => {
        tr.volume = v;
        restartSoon();
        save();
      },
    });
    if (i === state.selected) k.el.classList.add("sel");
    all.append(k.el);
  });
  mixBox.append(h("div", { class: "muted", style: "margin-top:10px" }, "弾く強さ（トラックごと。強いほど大きく、音色も少し硬くなる。「頭打ち」から上は変わらない。0 でも音は消えない）"), all);
  if (!t) return;
  const strips = h("div", { class: "strips" });
  // 選んでいるトラックの左右の位置（500＝まん中）
  selPanKnob = createKnob({
    label: "左右の位置", hint: "音を置く左右の場所（500＝まん中）", scale: PAN_SCALE, value: t.pan ?? 0, def: 0, format: panText,
    onInput: (v) => {
      t.pan = v;
      selPanBar?.set(v);
      refreshGainUiSoon();
      restartSoon();
      save();
    },
  });
  strips.append(selPanKnob.el);
  const buttons = h("div", { class: "row" });
  for (const it of MIX_ITEMS) {
    const cur = it.get(t);
    const on = cur !== undefined;
    const b = h("button", { type: "button", class: on ? "on" : "", title: it.knob.hint }, `${on ? "✓ " : "＋ "}${it.knob.label}`);
    b.onclick = () => {
      it.set(t, on ? undefined : it.knob.def);
      restartSoon();
      save();
      renderMix();
      // 足したときも外したときも、「音づくり」の同じつまみは、元の値の位置になる
      ampPanelKnobs.get(it.key)?.setValue(it.knob.def);
    };
    buttons.append(b);
    if (on) {
      const k = knobOf(it.knob, cur, (v) => {
        it.set(t, v);
        ampPanelKnobs.get(it.key)?.setValue(v);
        // 空気感（残響）が違うトラックは、別の通り道になる。まとまりが変わったら、音量の列を合わせる
        if (it.key === "reverb") refreshGainUiSoon();
        restartSoon();
        save();
      });
      if (it.key === "drive" || it.key === "tone" || it.key === "level") mixAmpKnobs.set(it.key, k);
      strips.append(k.el);
    }
  }
  mixBox.append(h("div", { class: "muted", style: "margin-top:10px" }, `「${instLabel(t.instrument)}」の左右の位置と、足す音（ボタンを押すと、その音のつまみが出ます。もう一度押すと外れます）`), buttons, strips);
  renderFx(t);
}

const AMP_TYPES: [AmpSetting["type"], string][] = [
  ["auto", "おまかせ（曲の設定どおり）"], ["clean", "クリーン"], ["overdrive", "オーバードライブ"], ["distortion", "ディストーション"], ["metal", "メタルゾーン"], ["prs", "なめらかなリード（PRS風）"], ["plugin", "追加したアンプ（アンプ定義ファイル）"], ["nam", "NAMのアンプモデル（実機を学習したもの）"],
  ["jazz", "ジャズ（太く柔らかい）"], ["blues", "ブルース（浅く温かい歪み）"], ["funk", "ファンク（明るく歯切れよい）"], ["crunch", "クランチ（ざらっと浅い歪み）"], ["hardrock", "ハードロック（深い歪み）"], ["punk", "パンク（勢いのある歪み）"], ["fuzz", "ファズ（荒々しく不穏）"], ["shoegaze", "シューゲイザー（霞んだ音の壁）"], ["lofi", "ローファイ（古い録音）"], ["loudmetal", "ラウドメタル（重く密度の高い歪み）"], ["loudrock", "ラウドロック（太く前に出る歪み）"], ["delicate", "繊細（歪ませず弱い音の粒が聞こえる）"], ["crystal", "透明（透き通るクリーン・耳にやさしい）"], ["lead", "リード（浅い歪み・中域が厚く歌う）"], ["modernHigh", "モダン高ゲイン（締まった刻み・ゲート付き）"], ["sparkleClean", "きらびやかなクリーン（歪みなし）"], ["jpopClean", "J-POPクリーン（歪みなし・粒をそろえる）"], ["retro8bit", "レトロ8bit（粗い階段の音）"], ["radio", "ラジオ・電話（遠くの音）"],
];
function renderAmp(): void {
  renderMix();
  ampBox.replaceChildren();
  ampPanelKnobs.clear();
  const t = state.score.tracks[state.selected];
  if (!t) return;
  const amp: AmpSetting = t.amp ?? { type: "auto" };
  const change = (next: AmpSetting): void => {
    t.amp = next.type === "auto" && next.drive === undefined && next.tone === undefined && next.level === undefined ? undefined : next;
    restartSoon();
    save();
  };
  const typeSel = select(AMP_TYPES.map(([k, l]) => [k, l] as [string, string]), amp.type);
  typeSel.onchange = () => {
    const type = typeSel.value as AmpSetting["type"];
    change({ ...amp, type, ...(type === "genre" && !amp.preset ? { preset: "rock" as AmpPresetName } : {}) });
    renderAmp();
  };
  // 歪み・明るさ・出力のつまみ（1〜1000。ダブルクリックで元の値＝書かない状態にもどる）。ミキサーに同じつまみが出ていれば、そちらも合わせる
  const ampKnob = (key: "drive" | "tone" | "level", label: string): HTMLElement => {
    const spec = TRACK_KNOBS[key];
    const k = knobOf(spec, amp[key] ?? spec.def, (v, reset) => {
      change({ ...(t.amp ?? amp), [key]: reset ? undefined : v });
      // ミキサーに同じつまみが出ていれば合わせる。まだ出ていない（いま初めて値が入った）・元にもどした ときは、ミキサーを描き直す
      // （描き直さないと、ミキサーのボタンが「＋ 歪み」のまま残り、押すと、いま決めた値を消してしまう）
      const shown = mixAmpKnobs.get(key);
      if (reset || !shown) renderMix(); else shown.setValue(v);
    }, label);
    ampPanelKnobs.set(key, k);
    return k.el;
  };
  const row = h("div", { class: "row" }, field(`「${instLabel(t.instrument)}」のアンプ`, typeSel),
    h("div", { class: "strips" }, ampKnob("drive", "歪みの深さ"), ampKnob("tone", "高音の明るさ"), ampKnob("level", "出力の大きさ")));
  ampBox.append(row);
  // 箱・マイク・タイト・ゲート・歪みの曲線（任意。空欄は、アンプの種類ごとの既定のまま）
  if (!["auto", "nam", "plugin", "genre"].includes(amp.type)) {
    const opt = <K extends "cab" | "mic" | "curve">(key: K, label: string, list: [string, string][]): HTMLElement => {
      const sel = select([["", "（既定）"], ...list], (amp[key] as string | undefined) ?? "");
      sel.onchange = () => change({ ...(t.amp ?? amp), [key]: sel.value || undefined });
      return field(label, sel);
    };
    ampBox.append(h("div", { class: "row", style: "margin-top:8px" },
      opt("cab", "スピーカーの箱", [["closed", "締まる"], ["open", "開放的"], ["dark", "暗い"], ["bright", "明るい"]]),
      opt("mic", "マイクの位置", [["center", "正面（明るい）"], ["edge", "端寄り（丸い）"], ["off", "斜め（温かい）"], ["far", "遠い（柔らかい）"]]),
      opt("curve", "歪みの曲線", [["tanh", "標準"], ["softsqrt", "なめらか"], ["diode", "上下で違う"], ["deadzone", "不感帯"]]),
      h("div", { class: "strips" },
        knobOf(TRACK_KNOBS.tight, amp.tight ?? 0, (v) => change({ ...(t.amp ?? amp), tight: v || undefined }), "タイト（歪みの前の締め）").el,
        knobOf(TRACK_KNOBS.gate, amp.gate ?? 0, (v) => change({ ...(t.amp ?? amp), gate: v || undefined }), "ノイズゲートの深さ").el)));
  }
  if (amp.type === "genre") {
    const presetSel = select(AMP_PRESET_NAMES.map((k) => [k, `${AMP_PRESETS[k].label}（${AMP_PRESETS[k].genre}）`] as [string, string]), amp.preset ?? "rock");
    presetSel.onchange = () => change({ ...(t.amp ?? amp), type: "genre", preset: presetSel.value as AmpPresetName });
    ampBox.append(h("div", { class: "row", style: "margin-top:8px" }, field("ジャンル", presetSel)),
      h("div", { class: "muted", style: "margin-top:4px" }, "ジャンルごとに、歪み・低音／中音／高音・キャビネットを組み合わせたアンプです（ブラウザの音の部品だけで作った無料のもの。実在の機材の再現ではありません）。ギター以外（ピアノ・シンセ・声など）にもかけられます。"));
  }
  if (amp.type === "plugin") {
    const list: [string, string][] = [["", "（アンプを選ぶ）"], ...[...ampLibrary.values(), ...Object.values(state.score.ampPlugins ?? {}).filter((d) => !ampLibrary.has(d.id))].map((d) => [d.id, `${d.label}${d.license ? `［${d.license}］` : ""}`] as [string, string])];
    const pluginSel = select(list, amp.plugin ?? "");
    pluginSel.onchange = () => {
      const def = ampLibrary.get(pluginSel.value) ?? state.score.ampPlugins?.[pluginSel.value];
      // 選んだアンプの定義は、曲（プロジェクト）の中にも入れておく（ほかのパソコンでも同じ音になるように）
      if (def) state.score.ampPlugins = { ...(state.score.ampPlugins ?? {}), [def.id]: def };
      change({ ...(t.amp ?? amp), type: "plugin", plugin: pluginSel.value || undefined });
      renderAmp();
    };
    const pick = h("input", { type: "file", accept: ".json,application/json", hidden: "" });
    pick.onchange = () => {
      const f = pick.files?.[0];
      if (f) void f.text().then((text) => addAmpPlugin(JSON.parse(text), true));
      pick.value = "";
    };
    const load = h("button", { type: "button" }, "アンプ定義（.sunshine-amp.json）を読み込む");
    load.onclick = () => pick.click();
    const irPick = h("input", { type: "file", accept: ".wav,audio/wav", hidden: "" });
    irPick.onchange = () => {
      const f = irPick.files?.[0];
      if (!f) return;
      void f.arrayBuffer().then((buf) => {
        const bytes = new Uint8Array(buf);
        let bin = "";
        for (let k = 0; k < bytes.length; k += 0x8000) bin += String.fromCharCode(...bytes.subarray(k, k + 0x8000));
        const id = `ir-${f.name.toLowerCase().replace(/\.wav$/, "").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "") || "cab"}`;
        const def = addAmpPlugin({ format: "sunshine-amp", version: 1, id, label: `キャビネットIR: ${f.name}`, license: "利用者が用意したIR（規約は各自で確認）", stages: [{ type: "gain", value: 4 }, { type: "drive", shape: "soft", hardness: 3 }, { type: "ir", wav: btoa(bin), mix: 1 }, { type: "gain", value: 0.6 }] }, true);
        if (def) pluginSel.value = def.id;
      });
      irPick.value = "";
    };
    const ir = h("button", { type: "button" }, "キャビネットIR（.wav）からアンプを作る");
    ir.onclick = () => irPick.click();
    const folderBtn = h("button", { type: "button" }, "アンプの追加フォルダを開く");
    folderBtn.onclick = () => void desktop?.openAmpFolder();
    ampBox.append(h("div", { class: "row", style: "margin-top:8px" }, field("追加したアンプ", pluginSel), load, pick, ir, irPick, ...(desktop ? [folderBtn] : [])),
      h("div", { class: "muted", style: "margin-top:4px" }, "ほかのアンプシミュレーターを、アンプ定義ファイル（歪み・イコライザー・キャビネットIR・自作の処理・NAMモデルの組み合わせ）として追加できます。書き方は docs/design/amp-plugins.md。デスクトップ版では、「アンプの追加フォルダ」に置くと起動時に読み込みます。"));
  }
  if (amp.type === "nam") {
    const file = h("input", { type: "file", accept: ".nam,application/json", hidden: "" });
    file.onchange = () => {
      const f = file.files?.[0];
      if (!f) return;
      void f.text().then((text) => {
        try {
          JSON.parse(text);
        } catch {
          ui.status.textContent = "NAMモデルとして読めませんでした（.namファイルを選んでください）。";
          return;
        }
        const key = f.name.replace(/\.nam$/i, "");
        state.score.namModels = { ...(state.score.namModels ?? {}), [key]: text };
        change({ ...(t.amp ?? amp), type: "nam", model: key });
        ui.status.textContent = `NAMモデル「${key}」を読み込みました。`;
        renderAmp();
      });
    };
    const load = h("button", { type: "button" }, "ほかのモデル（.nam）を読み込む");
    load.onclick = () => file.click();
    const models: [string, string][] = [["", "（モデルを選ぶ）"], ...Object.entries(BUILTIN_NAM).map(([k, v]) => [k, `同梱: ${v.label}`] as [string, string]), ...Object.keys(state.score.namModels ?? {}).map((k) => [k, `読み込んだモデル: ${k}`] as [string, string])];
    const modelSel = select(models, amp.model ?? "");
    modelSel.onchange = () => {
      change({ ...(t.amp ?? amp), type: "nam", model: modelSel.value || undefined });
      renderAmp();
    };
    ampBox.append(h("div", { class: "row", style: "margin-top:8px" }, field("NAMのモデル", modelSel), load, file, h("span", { class: "muted" }, amp.model ? "" : "モデルを選ぶまでは、元の音のまま")),
      h("div", { class: "muted", style: "margin-top:4px" }, "NAMは、実際のアンプを学習した無料のアンプシミュレーターです。同梱のモデルは、NAMの作者がMITライセンスで公開している見本です。ほかのモデル（.nam）は、配布元の利用規約（商用利用・再配布）を確認してから使ってください。「歪みの深さ」はモデルへ入る音の大きさになります。ゲームには、NAMモデルは入れません（ふつうのアンプの音になります）。"));
  }
}

// ── AIに作曲してもらう（デスクトップ版だけ。APIキーはアプリ本体の側で暗号化して保存し、画面には渡さない） ──
interface DesktopKeyStatus {
  hasKey: boolean;
  last4: string;
  canSave: boolean;
}
interface DesktopApi {
  keyStatus(): Promise<DesktopKeyStatus>;
  setKey(key: string): Promise<DesktopKeyStatus>;
  clearKey(): Promise<DesktopKeyStatus>;
  compose(req: { model: string; effort: string; request: string; system: string; schema: unknown; continue: boolean }): Promise<{ text: string; usage: { input: number; output: number } }>;
  listAmpPlugins(): Promise<{ file: string; text: string }[]>;
  encodeMp3?(channels: Float32Array[], sampleRate: number, kbps: number): Promise<Uint8Array>;
  openAmpFolder(): Promise<void>;
}
const desktop = (window as unknown as { sunshineDesktop?: DesktopApi }).sunshineDesktop;
/** AI作曲のスタイルボタン。text は依頼に足すヒント（既存の曲・作品名は書かない。ジャンルの作り方だけ）。 */
const AI_STYLES: { label: string; hint: string; text: string; sound?: string }[] = [
  { label: "メロコア", hint: "疾走感・ギターのリフ・サビで盛り上がる", text: "メロディックなパンク（メロコア）。bpm 170〜190、8分刻みのリフ、ツーバスなし、サビでメロディが高く伸びる。ギターは厚い歪み、リードは歌うように。曲の終わりは勢いよく。", sound: "punk-run" },
  { label: "バラード", hint: "ゆっくり・ピアノと弦", text: "バラード。bpm 60〜80。ピアノと弦の長い音（パートに patch の violin・cello・flute を足すと本物の録音の弦・フルートで鳴る）、休符を生かす。サビで少しずつ広がり、最後は静かに終わる。", sound: "ballad-piano-strings" },
  { label: "ゲームのフィールド", hint: "冒険・広がり・ループできる", text: "RPGのフィールド曲。bpm 100〜130、長調、大きな跳躍と長い音。くり返し流れても飽きないよう、終わりを最初につなげる（ループ）。", sound: "game-town" },
  { label: "ボス戦", hint: "重く激しい・盛り上げる", text: "RPGのボス戦。bpm 150〜180、短調。ブラス（patch の horn・trumpet・trombone）・合唱の壁、ティンパニ（patch: timpani）、重い低音、ドラムは激しく。途中で一度静まってからサビに戻る。", sound: "game-boss" },
  { label: "通常戦闘", hint: "テンポ速め・刻み", text: "RPGの通常戦闘。bpm 150〜190、短調。刻みとキックで勢いよく、入りは短く、ループできる。", sound: "game-battle" },
  { label: "町・村", hint: "やさしい・ドラムなし", text: "町や村の曲。bpm 80〜110、長調。ハープ・フルート（patch: flute）・クラリネット（patch: clarinet）・ギターでドラムなし、あたたかくのどか。", sound: "game-town" },
  { label: "ダンジョン・不穏", hint: "暗い・余韻・静か", text: "ダンジョン・不穏な場面。bpm 60〜90、短調。余韻の長いパッド・低い弦（patch: cello・contrabass）・単音、ドラムは少なめか無し。", sound: "game-dungeon" },
  { label: "J-POPバンド", hint: "明るいバンド・サビが強い", text: "J-POPのバンド曲。bpm 120〜170、王道のコード進行、Aメロは低く語り、Bメロでせり上げ、サビで一気に高く。クリーンと歪みのギターを使い分ける。", sound: "jpop-bright" },
  { label: "ローファイ", hint: "ゆるい・夜・作業用", text: "ローファイ。bpm 70〜90、やわらかいエレピとゆるいドラム、ざらっとした質感。", sound: "lofi-keys" },
  { label: "和風", hint: "琴・尺八・和の旋律", text: "和風。都節（陰旋法）の旋律、琴・尺八・三味線、和太鼓風のタム。", sound: "wafu-calm" },
  { label: "ジャズ", hint: "スイング・ウォーキングベース", text: "ジャズ。bpm 120〜180、スイング、7thコード、ウォーキングベース、テーマとアドリブ（ピアノ・ウッドベース・トランペット patch: trumpet）。", sound: "jazz-trio" },
  { label: "EDM", hint: "4つ打ち・シンセ", text: "EDM。bpm 125〜140、4つ打ち、ビルドアップからドロップ、シンセのリード。", sound: "house-duck" },
];
const aiBox = h("div", {});
function buildAiPanel(api: DesktopApi): void {
  const keyIn = h("input", { type: "password", placeholder: "sk-ant-…", autocomplete: "off", style: "min-width:240px" });
  const keySave = h("button", { type: "button" }, "キーを保存");
  const keyClear = h("button", { type: "button" }, "キーを消す");
  const keyInfo = h("span", { class: "muted" });
  const modelSel = select([["claude-opus-5-5", "Claude Opus 5.5（いちばん上手）"], ["claude-sonnet-5-5", "Claude Sonnet 5.5（速い・安い）"]], "claude-opus-5-5");
  const effortSel = select([["low", "さっと"], ["medium", "ふつう"], ["high", "じっくり"]], "medium");
  const req = h("textarea", { rows: "3", style: "width:100%", placeholder: "例: 雪の降る港町の夜。やさしいピアノとストリングス、少しさみしいけれどあたたかい。70秒くらい。" });
  const newBtn = h("button", { class: "primary", type: "button" }, "AIに曲を作ってもらう");
  const fixBtn = h("button", { type: "button", disabled: "" }, "いま開いている案をAIに直してもらう");
  const msg = h("div", { class: "muted", style: "margin-top:6px;white-space:pre-wrap" });
  const show = (st: DesktopKeyStatus): void => {
    keyInfo.textContent = st.hasKey ? `保存済み（末尾 …${st.last4}）${st.canSave ? "・OSの機能で暗号化" : "・このパソコンでは暗号化できないため、終了すると消えます"}` : "まだ入っていません";
    keyClear.disabled = !st.hasKey;
  };
  void api.keyStatus().then(show);
  keySave.onclick = () => {
    const key = keyIn.value.trim();
    keyIn.value = "";
    void api.setKey(key).then(show).catch((e: unknown) => (msg.textContent = (e as Error).message.replace(/^Error invoking remote method '[^']+': (Error: )?/, "")));
  };
  keyClear.onclick = () => void api.clearKey().then(show);
  // ── スタイルボタン（押すと、そのジャンルの作り方のヒントが依頼に足される。複数選べる） ──
  const picked = new Set<string>();
  const styleRow = h("div", { class: "row", style: "margin-top:8px;flex-wrap:wrap" });
  for (const st of AI_STYLES) {
    const b = h("button", { type: "button", title: st.hint }, st.label);
    b.onclick = () => {
      if (picked.has(st.label)) picked.delete(st.label);
      else picked.add(st.label);
      b.classList.toggle("on", picked.has(st.label));
    };
    styleRow.append(b);
  }
  const countSel = select([["1", "1案"], ["2", "2案（聴き比べる）"], ["3", "3案（聴き比べる）"]], "2");
  const autoSrc = h("input", { type: "checkbox", checked: "" }) as HTMLInputElement;
  const autoSrcLabel = h("label", { class: "muted", style: "display:flex;gap:6px;align-items:center;margin-top:6px" }, autoSrc, "スタイルを1つ選んだときは、そのジャンルに合う音源（ベース・ドラム・ギター・オーケストラ・ピアノ）に自動で切りかえる");
  const candBox = h("div", { style: "margin-top:8px" });
  interface Cand { title: string; description: string; json: string; score: Score; warnings: string[]; sec: number; bpm: number }
  let current: Cand | null = null;
  const clean = (e: unknown): string => (e as Error).message.replace(/^Error invoking remote method '[^']+': (Error: )?/, "");
  const styleText = (): string => AI_STYLES.filter((st) => picked.has(st.label)).map((st) => `【${st.label}】${st.text}`).join("\n");
  const open = (c: Cand): void => {
    current = c;
    loadScore(c.score, c.title || "AIの曲");
    // スタイルボタンを1つだけ選んでいたら、そのジャンルに合う音源（ベース・ドラム・ギター・オーケストラ・ピアノ）に切りかえる（音量・ミックスは変えない）
    const chosen = AI_STYLES.filter((st) => picked.has(st.label) && st.sound);
    if (autoSrc.checked && chosen.length === 1 && SOUND_SETS[chosen[0].sound!]) void applySetOverlays(SOUND_SETS[chosen[0].sound!]);
    fixBtn.disabled = false;
    msg.textContent = `開きました: 「${c.title}」— ${c.description}`;
  };
  const renderCands = (cands: Cand[]): void => {
    candBox.replaceChildren();
    cands.forEach((c, i) => {
      const b = h("button", { type: "button", class: c === current ? "on" : "" }, `案${i + 1}を開く`);
      b.onclick = () => {
        open(c);
        renderCands(cands);
      };
      candBox.append(h("div", { class: "row", style: "margin-top:4px;align-items:center" }, b, h("span", { class: "muted" }, `「${c.title}」 BPM ${c.bpm}・約${Math.round(c.sec)}秒 — ${c.description}${c.warnings.length ? `（注意 ${c.warnings.length}件）` : ""}`)));
    });
  };
  /** 1案ぶん作る（AIの答えを曲に直す。形式のまちがいは、1回だけ理由を伝えて直してもらう）。 */
  const makeOne = async (request: string): Promise<{ cand: Cand; used: { input: number; output: number } }> => {
    let answer = await api.compose({ model: modelSel.value, effort: effortSel.value, request, system: AI_SONG_GUIDE, schema: AI_SONG_SCHEMA, continue: false });
    let used = { ...answer.usage };
    let built;
    try {
      built = aiSongToScore(JSON.parse(answer.text));
    } catch (first) {
      answer = await api.compose({ model: modelSel.value, effort: effortSel.value, request: `${request}\n\n前の答えに、次のまちがいがありました: ${(first as Error).message}\n直した曲を、同じ形式でもう一度書いてください。`, system: AI_SONG_GUIDE, schema: AI_SONG_SCHEMA, continue: false });
      used = { input: used.input + answer.usage.input, output: used.output + answer.usage.output };
      built = aiSongToScore(JSON.parse(answer.text));
    }
    return { cand: { title: built.song.title, description: built.song.description, json: answer.text, score: built.score, warnings: built.warnings, sec: getScoreDurationSec(built.score), bpm: built.score.tempoBpm }, used };
  };
  let busy = false;
  const run = async (fix: boolean): Promise<void> => {
    const user = req.value.trim();
    const styles = styleText();
    if (!user && !styles && !fix) {
      msg.textContent = "どんな曲がほしいかを書くか、スタイルのボタンを押してください。";
      return;
    }
    if (fix && !current) return;
    if (fix && !user) {
      msg.textContent = "どう直したいかを書いてください（例: サビをもっと盛り上げて、テンポを少し速く）。";
      return;
    }
    if (busy) return;
    busy = true;
    newBtn.disabled = true;
    fixBtn.disabled = true;
    const n = fix ? 1 : Number(countSel.value) || 1;
    msg.textContent = `AIが作曲しています…（${n}案。30秒〜数分かかります）`;
    const requests = fix && current
      ? [`次の曲（JSON）を、下の直し方に合わせて直してください。直したところ以外は、なるべくそのままにして、同じ形式の曲全体を書いてください。\n直し方: ${user}\n\n曲:\n${current.json}`]
      : Array.from({ length: n }, (_, i) => `${styles ? `${styles}\n` : ""}${user}${n > 1 ? `\n\n（これは${n}案のうちの${i + 1}案めです。ほかの案と、調・テンポ・構成・楽器の入り方を変えて、聴き比べて選べるようにしてください。）` : ""}`);
    try {
      const results = await Promise.allSettled(requests.map((r) => makeOne(r)));
      const ok = results.flatMap((r) => (r.status === "fulfilled" ? [r.value] : []));
      const errors = results.flatMap((r) => (r.status === "rejected" ? [clean(r.reason)] : []));
      if (ok.length === 0) {
        msg.textContent = errors[0] ?? "曲を作れませんでした。";
        return;
      }
      const cands = ok.map((o) => o.cand);
      const used = ok.reduce((t, o) => ({ input: t.input + o.used.input, output: t.output + o.used.output }), { input: 0, output: 0 });
      open(cands[0]);
      renderCands(cands);
      msg.textContent += `\n使ったトークン: 入力 ${used.input}・出力 ${used.output}${errors.length ? `\nできなかった案: ${errors.length}件（${errors[0]}）` : ""}${cands[0].warnings.length ? `\n注意（案1）:\n${cands[0].warnings.join("\n")}` : ""}`;
    } catch (e) {
      msg.textContent = clean(e);
    } finally {
      busy = false;
      newBtn.disabled = false;
      fixBtn.disabled = !current;
    }
  };
  newBtn.onclick = () => void run(false);
  fixBtn.onclick = () => void run(true);
  aiBox.append(
    h("div", { class: "row" }, field("Anthropic APIキー", keyIn), keySave, keyClear, keyInfo),
    h("div", { class: "row", style: "margin-top:8px" }, field("モデル", modelSel), field("考える深さ", effortSel), field("いくつ作る？", countSel)),
    h("div", { class: "muted", style: "margin-top:8px" }, "スタイル（押すと、そのジャンルの作り方が依頼に足されます。複数選べます）"),
    styleRow, autoSrcLabel,
    h("div", { style: "margin-top:8px" }, req),
    h("div", { class: "row", style: "margin-top:8px" }, newBtn, fixBtn),
    msg,
    candBox,
    h("div", { class: "muted", style: "margin-top:6px" }, "APIキーは、このパソコンの中だけに暗号化して保存し、Anthropic（api.anthropic.com）との通信にだけ使います。使った分の料金は、キーの持ち主にかかります（https://console.anthropic.com）。案の数だけ料金がかかります。AIには、既存の曲をまねしないよう指示しています。"),
  );
}
if (desktop) {
  buildAiPanel(desktop);
  // アンプの追加フォルダのアンプを読み込む
  void desktop.listAmpPlugins().then((files) => {
    const bad: string[] = [];
    for (const f of files) {
      try {
        const def = validateAmpPlugin(JSON.parse(f.text));
        ampLibrary.set(def.id, def);
      } catch (e) {
        bad.push(`${f.file}: ${(e as Error).message.split("\n")[0]}`);
      }
    }
    if (files.length) ui.status.textContent = `アンプの追加フォルダから ${files.length - bad.length} 個のアンプを読み込みました${bad.length ? `（読めなかったもの: ${bad.join(" / ")}）` : ""}。`;
    renderAmp();
  });
}
else aiBox.append(h("div", { class: "muted" }, "AI作曲（Anthropic APIキーを使う）は、デスクトップ版で使えます。Claude Code から作るときは、コネクタ（tools/mcp/server.mjs）か /compose-song を使ってください。"));

// ── 実際の楽器を録る（オーディオインターフェース） ──
const recDevSel = h("select", { style: "max-width:260px" }, h("option", { value: "" }, "（「使う」を押してください）"));
const recUseBtn = h("button", { type: "button" }, "オーディオインターフェースを使う");
const recModeSel = select([["in1", "入力1（左）だけ・モノラル"], ["in2", "入力2（右）だけ・モノラル"], ["stereo", "ステレオ（入力1・2）"]], "in1");
const recTargetSel = h("select", {});
const recMonitor = h("input", { type: "checkbox" });
const recLatency = h("input", { type: "number", min: "-500", max: "1000", value: "", placeholder: "自動", style: "width:80px" });
const recBtn = h("button", { class: "primary", type: "button", disabled: "" }, "● 録音");
const recStopBtn = h("button", { type: "button", disabled: "" }, "■ 録音を止める");
const recInfo = h("div", { class: "muted", style: "margin-top:6px;white-space:pre-wrap" }, "ギター・ベースはライン（楽器の端子）で入力1へ、声やアコースティック楽器はマイクで。録音は、ピアノロールで最後にクリックした位置から始まります。");
const audioBox = h("div", { class: "tracks", style: "margin-top:8px;max-height:280px" });
let liveInput: LiveInput | null = null;
let recording: { rec: Recording; startCtx: number; songStartAt: number | null; startBeat: number; target: number } | null = null;

function audioTracks(): AudioTrack[] {
  state.score.audioTracks ??= [];
  return state.score.audioTracks;
}
function renderRecTargets(): void {
  const keep = recTargetSel.value;
  recTargetSel.replaceChildren(h("option", { value: "new" }, "新しい録音トラック"), ...audioTracks().map((t, i) => h("option", { value: String(i) }, `${i + 1}. ${t.name}`)));
  recTargetSel.value = [...recTargetSel.options].some((o) => o.value === keep) ? keep : "new";
}
const AUDIO_AMPS = (): [string, string][] => [
  ["auto", "アンプなし（そのまま）"], ["clean", "クリーン"], ["overdrive", "オーバードライブ"], ["distortion", "ディストーション"], ["metal", "メタルゾーン"], ["prs", "なめらかなリード"],
  ...AMP_TYPES.filter(([k]) => !["auto", "clean", "overdrive", "distortion", "metal", "prs", "plugin", "nam"].includes(k)).map(([k, l]) => [k, `ジャンル: ${l}`] as [string, string]),
  ...[...ampLibrary.values()].map((d) => [`plugin:${d.id}`, `追加: ${d.label}`] as [string, string]),
  ...Object.keys(BUILTIN_NAM).map((k) => [`nam:${k}`, `NAM: ${BUILTIN_NAM[k].label}`] as [string, string]),
];
function ampToKey(a?: AmpSetting): string {
  if (!a || a.type === "auto") return "auto";
  if (a.type === "genre") return `genre:${a.preset ?? "rock"}`;
  if (a.type === "plugin") return `plugin:${a.plugin}`;
  if (a.type === "nam") return `nam:${a.model}`;
  return a.type;
}
function keyToAmp(k: string): AmpSetting | undefined {
  if (k === "auto") return undefined;
  const [type, rest] = k.split(":");
  if (type === "genre") return { type: "genre", preset: rest as AmpPresetName };
  if (type === "plugin") {
    const def = ampLibrary.get(rest);
    if (def) state.score.ampPlugins = { ...(state.score.ampPlugins ?? {}), [def.id]: def };
    return { type: "plugin", plugin: rest };
  }
  if (type === "nam") return { type: "nam", model: rest };
  return { type: type as AmpSetting["type"] };
}
function renderAudioTracks(): void {
  audioBox.replaceChildren();
  audioTracks().forEach((t, i) => {
    const name = h("input", { type: "text", value: t.name, style: "width:120px" });
    name.onchange = () => {
      t.name = name.value || `録音 ${i + 1}`;
      renderRecTargets();
      save();
    };
    const vol = bar("trk-vol", "音量", volumeScale(t.volume, 1.5), t.volume, (v) => {
      t.volume = v;
      restartSoon();
      save();
    });
    const pan = bar("trk-pan", "左右の位置", PAN_SCALE, t.pan, (v) => {
      t.pan = v;
      restartSoon();
      save();
    }, panText, undefined, "左右");
    const amp = select(AUDIO_AMPS(), ampToKey(t.amp));
    amp.onchange = () => {
      t.amp = keyToAmp(amp.value);
      if (liveInput && recMonitor.checked && recTargetSel.value === String(i)) liveInput.setMonitor(true, t.amp, effectiveScore());
      restartSoon();
      save();
    };
    const mute = h("button", { type: "button", class: t.muted ? "on" : "", title: "ミュート" }, "M");
    mute.onclick = () => {
      t.muted = !t.muted;
      renderAudioTracks();
      restartSoon();
      save();
    };
    const undo = h("button", { type: "button", title: "最後の録音を消す" }, "↶");
    undo.onclick = () => {
      t.clips.pop();
      renderAudioTracks();
      restartSoon();
      save();
    };
    const del = h("button", { type: "button", title: "この録音トラックを消す" }, "✕");
    del.onclick = () => {
      if (!window.confirm(`録音トラック「${t.name}」を消しますか？（元に戻せません）`)) return;
      audioTracks().splice(i, 1);
      renderAudioTracks();
      renderRecTargets();
      restartSoon();
      save();
    };
    const secs = t.clips.reduce((sum, c) => sum + c.seconds, 0);
    audioBox.append(h("div", { class: "trk", title: `${t.clips.length}回の録音・合計${secs.toFixed(1)}秒` }, h("div", { class: "nm" }, name, h("span", { class: "muted" }, ` ${t.clips.length}回・${secs.toFixed(1)}秒`)), amp, h("div", { class: "bt" }, mute, undo, del), vol.el, pan.el));
  });
  if (audioTracks().length === 0) audioBox.append(h("div", { class: "muted" }, "録音トラックはまだありません。"));
}
recUseBtn.onclick = () => {
  void listInputs().then((list) => {
    recDevSel.replaceChildren(...list.map((d) => h("option", { value: d.id }, d.label)));
    recBtn.disabled = list.length === 0;
    recInfo.textContent = list.length ? `${list.length}個の入力が見つかりました。入力を選んで「● 録音」を押してください。ヘッドホンで聞いてください（スピーカーだと、音がマイクに回りこみます）。` : "入力が見つかりません。オーディオインターフェースをつないでから、もう一度押してください。";
  }).catch((e: unknown) => (recInfo.textContent = `使えませんでした: ${(e as Error).message}`));
};
async function ensureInput(): Promise<LiveInput> {
  const ctx = engine.audioContext();
  const key = `${recDevSel.value}|${recModeSel.value}`;
  if (liveInput && (liveInput as LiveInput & { key?: string }).key === key) return liveInput;
  liveInput?.close();
  liveInput = await openInput(ctx, recDevSel.value, recModeSel.value as InputMode, engine.clipDestination(), namHost);
  (liveInput as LiveInput & { key?: string }).key = key;
  return liveInput;
}
const targetAmp = (): AmpSetting | undefined => (recTargetSel.value === "new" ? undefined : audioTracks()[Number(recTargetSel.value)]?.amp);
recMonitor.onchange = () => {
  void ensureInput().then((inp) => inp.setMonitor(recMonitor.checked, targetAmp(), effectiveScore())).catch((e: unknown) => (recInfo.textContent = (e as Error).message));
};
recDevSel.onchange = recModeSel.onchange = () => {
  liveInput?.close();
  liveInput = null;
  if (recMonitor.checked) recMonitor.onchange?.(new Event("change"));
};
recTargetSel.onchange = () => {
  if (recMonitor.checked && liveInput) liveInput.setMonitor(true, targetAmp(), effectiveScore());
};
recBtn.onclick = () => {
  void (async () => {
    const ctx = engine.audioContext();
    const input = await ensureInput();
    if (recMonitor.checked) input.setMonitor(true, targetAmp(), effectiveScore());
    let target = recTargetSel.value === "new" ? -1 : Number(recTargetSel.value);
    if (target < 0) {
      audioTracks().push({ name: `録音 ${audioTracks().length + 1}`, volume: 1, pan: 0, clips: [] });
      target = audioTracks().length - 1;
      renderRecTargets();
      recTargetSel.value = String(target);
    }
    const rec = await startRecording(ctx, input);
    const startBeat = state.cursor;
    recording = { rec, startCtx: ctx.currentTime, songStartAt: null, startBeat, target };
    play((startBeat * 60) / state.score.tempoBpm);
    recBtn.disabled = true;
    recStopBtn.disabled = false;
    recInfo.textContent = "● 録音中… 弾き終わったら「■ 録音を止める」。";
  })().catch((e: unknown) => (recInfo.textContent = `録音を始められませんでした: ${(e as Error).message}`));
};
recStopBtn.onclick = () => {
  const r = recording;
  if (!r) return;
  recording = null;
  recStopBtn.disabled = true;
  void (async () => {
    const { channels, sampleRate } = await r.rec.stop();
    engine.stopBgm();
    state.playing = false;
    const ctx = engine.audioContext();
    // 録音の頭が、曲のどこにあたるか: （録音を始めた時刻 − 曲の頭の時刻 − 入出力の遅れ）
    const auto = (ctx.baseLatency ?? 0) + ((ctx as AudioContext & { outputLatency?: number }).outputLatency ?? 0);
    const latency = recLatency.value === "" ? auto : Number(recLatency.value) / 1000;
    const songStartAt = r.songStartAt ?? r.startCtx;
    let startSec = r.startCtx - songStartAt - latency;
    let skip = 0;
    if (startSec < 0) {
      skip = Math.round(-startSec * sampleRate);
      startSec = 0;
    }
    const songSec = getScoreDurationSec(state.score);
    const keepFrames = Math.max(0, Math.min(channels[0].length - skip, Math.round((songSec - startSec) * sampleRate)));
    if (keepFrames < sampleRate * 0.05) {
      recInfo.textContent = `録音が短すぎるので、捨てました（録れた長さ ${(channels[0].length / sampleRate).toFixed(2)}秒）。`;
      recBtn.disabled = false;
      return;
    }
    const trimmed = channels.map((c) => c.subarray(skip, skip + keepFrames));
    const flac = encodeFlac(trimmed, sampleRate);
    const track = audioTracks()[r.target];
    track.clips.push({ id: `c${Date.now().toString(36)}${Math.random().toString(36).slice(2, 6)}`, startBeat: (startSec * state.score.tempoBpm) / 60, flac: bytesToBase64(flac), seconds: keepFrames / sampleRate });
    renderAudioTracks();
    save();
    recInfo.textContent = `録音しました（${(keepFrames / sampleRate).toFixed(1)}秒・${channels.length === 2 ? "ステレオ" : "モノラル"}・ずれの補正 ${Math.round(latency * 1000)}ミリ秒）。▶ で聴けます。ずれて聞こえるときは「ずれの補正」を変えて録り直してください。`;
    recBtn.disabled = false;
  })().catch((e: unknown) => {
    recInfo.textContent = `録音を止められませんでした: ${(e as Error).message}`;
    recBtn.disabled = false;
  });
};
// 曲の頭の時刻（録音のずれの計算用）を、再生が始まった瞬間に記録する
function watchRecordingStart(): void {
  if (recording && recording.songStartAt === null && state.playing) {
    const pos = engine.getBgmPositionSec();
    if (pos > 0.02) recording.songStartAt = engine.audioContext().currentTime - pos;
  }
  requestAnimationFrame(watchRecordingStart);
}
watchRecordingStart();

// ── 画面を組み立てる ──
function renderAll(): void {
  renderTracks();
  renderAudioTracks();
  renderRecTargets();
  renderAmp();
  drawRoll();
  renderPro();
  ui.status.textContent = `${state.name}｜${state.score.tracks.length}トラック｜${mmss(getScoreDurationSec(state.score))}｜テンポ ${state.score.tempoBpm}`;
  lcdTempo.textContent = String(state.score.tempoBpm);
  lcdTracks.textContent = String(state.score.tracks.length).padStart(2, "0");
  lcdLen.textContent = mmss(getScoreDurationSec(state.score));
}
const composeBtn = h("button", { class: "primary", type: "button" }, "自動作曲");
composeBtn.onclick = composeAuto;
const specialBtn = h("button", { type: "button" }, "特別曲（3〜4分）を作る");
specialBtn.onclick = composeSpecial;


const saveBtn = h("button", { type: "button" }, "プロジェクトを保存");
saveBtn.onclick = exportProject;
const loadBtn = h("button", { type: "button" }, "プロジェクトを読み込む");
loadBtn.onclick = () => fileIn.click();

const lcdTempo = h("span", { class: "lcd-v" }, "120");
const lcdTracks = h("span", { class: "lcd-v" }, "0");
const lcdLen = h("span", { class: "lcd-v" }, "0:00");
const lcd = (label: string, value: HTMLElement): HTMLElement => h("div", { class: "lcd-cell" }, h("span", { class: "lcd-k" }, label), value);
ui.playBtn.textContent = "▶";
ui.playBtn.title = "再生（はじめから）";
ui.playBtn.setAttribute("aria-label", "再生（はじめから）");
setPauseLook(false);
ui.stopBtn.textContent = "■";
ui.stopBtn.title = "停止";
ui.stopBtn.setAttribute("aria-label", "停止");
for (const b of [ui.playBtn, ui.pauseBtn, ui.stopBtn]) b.classList.add("tp");
const panel = (code: string, title: string, ...kids: (Node | string)[]): HTMLElement =>
  h("section", { class: "panel" }, h("h2", {}, h("span", { class: "code" }, code), title), ...kids);
/** 横いっぱいに広げるパネル（つまみがたくさん並ぶミキサー用）。 */
const wide = (el: HTMLElement): HTMLElement => { el.classList.add("wide"); return el; };

app.append(
  h("header", { class: "topbar" },
    h("div", { class: "brand" }, h("div", { class: "logo", "aria-hidden": "true" }), h("div", {}, h("h1", {}, "SUNSHINE", h("b", {}, " COMPOSER")), h("div", { class: "sub" }, "サンシャイン作曲ソフト ・ 実楽器エンジン"))),
    h("div", { class: "transport" }, ui.playBtn, ui.pauseBtn, ui.stopBtn),
    h("div", { class: "lcd" }, h("div", { class: "lcd-time" }, ui.time), lcd("BPM", lcdTempo), lcd("TRK", lcdTracks), lcd("LEN", lcdLen)),
    h("div", { class: "seekwrap" }, ui.seek),
    h("div", { class: "row volopt" }, field("マスター音量", volIn)),
    // 音源の選択欄は数が多いので、折りたたむ（固定表示の上の帯が画面を占領しないように）
    h("details", { class: "topopts" },
      h("summary", {}, "音源・サウンドの設定（録音音源・ベース・ドラム・ギター・オーケストラ・ピアノ・サウンドセット）"),
      h("div", { class: "row", style: "margin-top:8px" }, field("サウンド", editionSel), field("録音音源", soundfontSel), field("ベース音源", bassSel), field("ドラム音源", drumsSel), field("ギター音源", guitarSel), field("オーケストラ音源", orchSel), field("ピアノ音源", pianoSel), field("サウンドセット", soundSetSel), field("参考の音", refToneSel))),
  ),
  h("div", { class: "daw" },
    panel("TRK", "トラック", ui.trackBox, h("div", { class: "row", style: "margin-top:8px" }, addTrackBtn),
      h("div", { class: "muted", style: "margin-top:4px" }, "1つのトラックは1度に1音だけ鳴ります（和音は、トラックを重ねて作ります）。")),
    panel("ROLL", "ピアノロール",
      h("div", { class: "row", style: "margin-bottom:8px" }, field("道具", toolSel), field("和音で足す", chordSel), field("クリックの間隔", gridSel), field("足す音の長さ", lenSel), clearBtn), selTools, h("div", { class: "info" }, ui.info), ui.rollBox,
      h("div", { class: "muted", style: "margin-top:4px" }, "和音: 根音をいま選んでいるトラックに、ほかの音をすぐ下の同じ楽器のトラック（うすく表示。足りなければ自動で作る）に入れます。")),
  ),
  h("div", { class: "grid" },
    wide(panel("PRO", `プロ音源（${PRO_SOUNDS.length}種類）`, proBox)),
    panel("AI", "AIに作曲してもらう（Claude）", aiBox),
    panel("PRJ", "曲を開く・1から作る",
      h("div", { class: "row" }, field("ゲームの曲（全曲）", openSongSel), field("サウンド", openEditionSel), openSongBtn),
      h("div", { class: "row", style: "margin-top:10px" }, field("拍子（上）", sigNum), h("span", { style: "align-self:end;padding-bottom:8px" }, "/"), field("拍子（下）", sigDen), field("テンポ", blankBpm), field("小節の数", blankBars), field("はじめの編成", blankTpl)),
      h("div", { class: "row", style: "margin-top:8px" }, blankBtn, applySigBtn),
      h("div", { class: "row", style: "margin-top:10px" }, openFileBtn),
      h("div", { class: "muted", style: "margin-top:6px" }, "拍子は自由に選べます（例: 4/4・3/4・6/8・7/8・5/4・13/16）。ゲームの曲は、開いて手直ししても、ゲームの元の曲は変わりません（保存・書き出し・ゲームへの登録で使えます）。")),
    panel("REC", "実際の楽器を録る（オーディオインターフェース）",
      h("div", { class: "row" }, recUseBtn, field("入力", recDevSel), field("入力のチャンネル", recModeSel)),
      h("div", { class: "row", style: "margin-top:8px" }, field("録音先", recTargetSel), h("label", { class: "row muted" }, recMonitor, "モニター（アンプを通した音を聞きながら録る）"), field("ずれの補正（ミリ秒）", recLatency)),
      h("div", { class: "row", style: "margin-top:8px" }, recBtn, recStopBtn),
      recInfo,
      audioBox),
    panel("KEY", "MIDIキーボード",
      h("div", { class: "row" }, midiConnectBtn, field("キーボード", midiDevSel), field("入力のしかた", midiModeSel)),
      midiInfo,
      h("div", { class: "muted", style: "margin-top:4px" }, "ステップ入力: 「足す音の長さ」ずつ進みます（ピアノロールをクリックした位置から）。リアルタイム録音: 再生しながら弾くと、「クリックの間隔」にそろえて入ります。録った音は、止めて再生し直すと聞こえます。")),
    panel("GEN", "自動作曲",
      h("div", { class: "row" }, field("曲名", nameIn), field("曲調", styleSel), field("調", tonicSel), field("長調・短調", modeSel)),
      h("div", { class: "row", style: "margin-top:8px" }, field("テンポ", bpmIn), field("乱数の種", h("div", { class: "row" }, seedIn, randomBtn)), field("長さ", secIn), field("拍子", beatsSel), field("疾走感（ボス戦向け）", driveChk)),
      h("div", { class: "row", style: "margin-top:10px" }, composeBtn),
      h("div", { class: "row", style: "margin-top:10px" }, field("特別曲の型", finaleSel), specialBtn, h("label", { class: "row muted" }, useFieldsChk, "上の調・テンポ・種を使う")),
      h("div", { class: "muted", style: "margin-top:6px" }, "同じ設定（乱数の種）からは、いつも同じ曲ができます。気に入らなければ🎲で種を変えてください。特別曲は、型ごとの調・テンポ・種で作ります（「上の調・テンポ・種を使う」で変えられます）。")),
    panel("CHD", "新しい曲（コード進行から）",
      h("div", { class: "row" }, field("コード進行（空白でくぎる）", nsChords), field("テンポ", nsBpm), field("拍子", nsBeats), field("1コードの長さ", nsBars), field("くり返し", nsRepeat), field("伴奏の雰囲気", nsFeel), field("メロディの楽器", nsLead)),
      h("div", { class: "row", style: "margin-top:8px" }, nsBtn),
      h("div", { class: "muted", style: "margin-top:4px" }, "ドラム・ベース・ギター・ピアノ・弦の伴奏を作り、最後に空のメロディのトラックを足します。ピアノロールでメロディを書き込んでください。読めるコード: C・Am・F#m7・Bbmaj7・Csus4・Gdim・Eaug など。")),
    wide(panel("MIX", "ミキサー（音を足して、つまみで調整）", mixBox)),
    panel("AMP", "音づくり（アンプ）", ampBox),
    panel("OUT", "書き出し",
      h("div", { class: "row" }, field("形式", exportSel), exportBtn, saveBtn, loadBtn, fileIn),
      h("div", { class: "row", style: "margin-top:10px" }, field("ゲーム用の曲ID", gameIdIn), field("使う場面", gameSceneIn), gameBtn),
      h("div", { class: "muted", style: "margin-top:6px" }, "音声とMIDIは、いま選んでいるサウンドの編成で書き出します。MusicXML・CSVは元の音符で書き出します。プロジェクトは、あとで続きから編集できます（このブラウザにも自動保存します）。")),
  ),
  h("footer", { class: "statusbar" }, h("span", { class: "led", "aria-hidden": "true" }), ui.status),
);
ui.rollBox.append(ui.canvas);
restore();
renderPro();
// はじめて開いたときの曲（自動で作った曲）にも、ミキサーの新しい決まりを入れておく（音は変わらない）
adoptMixRules(state.score);
renderAll();

// 再生位置の表示と、ピアノロールの再生位置の線（描き直さず、スクロールだけ追う）
const playhead = h("div", { class: "playhead", style: "display:none" });
ui.rollBox.style.position = "relative";
ui.rollBox.append(playhead);
function tick(): void {
  clipPlayer.tick(state.playing && !state.paused);
  const total = getScoreDurationSec(state.score);
  ui.seek.setAttribute("max", String(total));
  if (state.playing && !state.paused && !dragging) {
    const pos = engine.getBgmPositionSec();
    (ui.seek as HTMLInputElement).value = String(pos);
    ui.time.textContent = `${mmss(pos)} / ${mmss(total)}`;
    const beat = (pos * state.score.tempoBpm) / 60;
    const px = beat * PX;
    playhead.style.display = "block";
    playhead.style.left = `${px}px`;
    if (px < ui.rollBox.scrollLeft || px > ui.rollBox.scrollLeft + ui.rollBox.clientWidth - 40) ui.rollBox.scrollLeft = Math.max(0, px - 80);
  } else if (!state.playing) {
    playhead.style.display = "none";
  }
  requestAnimationFrame(tick);
}
tick();
