# PATCHES

Moki & Julio (AI-assisted) · version 1.0

## In plain words

Most files in this package are byte-for-byte copies of the files our computations produced. Some copies had to be changed before release, because they named folders on the machine where they ran. There are two kinds of change, and every one is listed here with the sha256 of the original. (1) Thirteen programs had the lines that named a lab folder rewritten so that they run from this package. (2) Text files (sealed bars, reports, logs, result files) had each lab folder name replaced by a placeholder such as `<LAB>`; this second kind is exactly reversible, and `python tools/check_pins.py` restores each file in memory and checks it against the hash of the original. No personal detail was found in any copied file, so nothing was redacted. Sources stay untouched in the working folder: everything was copied, nothing moved or deleted.

## Programs changed so that they run here

Byte-identical to their sources: `code/replay_x3.py` (the checker), `code/formula_x3.py`, `code/ising/verify_ising.py`, `referees/code/refchan.py`; `code/channel_spec.py` (from the certified-memory-channels release) and `code/ising/cert_backward2.py`, `code/ising/trapcommon.py` (from the certified-trapdoor-channel release).

| shipped file | original sha256 | lines | change |
|---|---|---|---|
| `code/xexact3.py` | `318a61eb05c88cf8de0dcc4ff4a01b6363617d4af85b12f2bc22cc314f259e95` | 48, 49 | the two lines that named the lab folders now point at the program's own folder (`HERE`, `X3`) |
| `code/xmodel3.py` | `181243de55191e4cd1ef5447f34808951ebcf396722c8945bf53682d24ba6281` | 16 | the import path (a lab folder) replaced by the program's own folder |
| `code/tamper_x3.py` | `857f432af9198bda03b07e25483f8ca88f12a9a8ec0ce7e29f81ceee43852882` | 20, 24 | the lab's memory-cap launcher removed from the command that runs the checker (two lines) |
| `code/crosscheck_x3.py` | `6f8c1e8d046989a74b1e600d872c86182ea3727801c7f6d8686def44419da6f0` | 9 | one import path (a lab folder) removed; the program's own folder was already on the path |
| `code/xmodel.py` | `e7c43998ca45ce9d7df575355b87cb7d63b25de739af2fd65035661d3cfd29c5` | 22, 23 | the two folders of our earlier releases replaced by the program's own folder (`channel_spec.py` is shipped next to it) |
| `code/xfloat.py` | `7d1192a24195b47983d00b9d697dd24bbc8c9e88093845f7249598b3e372381e` | 6, 95 | the import path replaced by the program's own folder; the output file of its stand-alone mode is written to the current folder |
| `code/ising/cert_ising_ub.py` | `16f6e6cb317f20e4046dcc656e574568a4866da00738f241e1f19a25b745065a` | 18, 66 | the import path replaced by the program's own folder; the optional start-table file is read from the current folder |
| `code/ising/cert_ising_lb.py` | `8478b5216fd4cc1f96f4ff85a4d54627fcc0d96ff4bbfbbae3fc00b0729b811b` | 16, 17, 22, 72 | the kernel and row modules are imported from the program's own folder; `KERNEL_PATH` and the hashed rows file point there too (four lines) |
| `code/ising/ising_rows.py` | `72944fb57bb760a64df8af745a29dd2b62621f1a678b3a8c4713eb5261fe0c53` | 21 | the kernel folder replaced by the program's own folder |
| `referees/code/ref_order2.py` | `0509404ce0232d3e5d8eba412ebe455cee934471ac893e09d3ea5f182a35746c` | 14 | the import path replaced by the program's own folder |
| `referees/code/ref_thm8.py` | `1eda4e1328d190d7213df19deb0f965e4fd57941bfe01b5024acef50e67de815` | 19, 58, 66 | the three data files it reads or writes are addressed relative to the program's folder (one helper line added after the imports) |
| `referees/code/ref_tie.py` | `33560de0109f279b1d5fb40b8838a2f136ab7ee2271dd2599b062aa039616290` | 18, 21, 122 | the import path and the two data files are addressed relative to the program's folder |
| `referees/code/ref_tie_teeth.py` | `53d6a1e4e4b8d173e9a1b3161ccd64777ae4f4f5528f84be0ad76edc4430d9da` | 18, 21, 122 | the import path and the two data files are addressed relative to the program's folder |

The original sha256 of the eight files under `code/` that were instruments of the sealed run X3 or of the floor run are the hashes pinned by those seals (bars/REPORT-X3.md, bars/BAR-ISLB1.md). The changed programs were run in a fresh copy of this package (transcripts/cleanroom/).

## Path placeholders (text copies)

Applied in this order; restored in reverse order.

| id | placeholder | stands for |
|---|---|---|
| R1 | `<MEMCAP>` | the lab's memory-cap launcher (usage lines, logs) (38 characters) |
| R2 | `<LAB-JSON>` | lab project root, JSON-escaped Windows form (19 characters) |
| R3 | `<LAB-WIN>` | lab project root, Windows form (17 characters) |
| R3b | `<LAB-MIX>` | lab project root, mixed-slash form (Python warning lines) (17 characters) |
| R4 | `<LAB>` | lab project root, forward-slash form (17 characters) |
| R5 | `<LAB-SH>` | lab project root, shell form (17 characters) |
| R6 | `<lab>` | lab project root, lower-case form (17 characters) |
| R7 | `<TOOLS>` | the lab's tool folder (18 characters) |
| R8 | `<LEAN>` | the lab's Lean project folder (13 characters) |
| R9 | `<TRAPDOOR>` | the lab's trapdoor-channel project folder (17 characters) |
| R10 | `<REPOS>` | the folder holding the lab's staged public repositories (24 characters) |

| File | Pinned | Original sha256 | Patched sha256 | Entries (count) |
|---|---|---|---|---|
| bars/AMENDMENT-ISUB1a.md | yes | `d5b31f65f2ed9d7d9ea9f38964cf21c2d507aa657e391ee2a912547c475dce2b` | `7061e6b2e41612ad63d146ab5665a78552bf6d13576af2e0acdb45969318a650` | R4 x1, R9 x1 |
| bars/BAR-ICF-amend1.md | yes | `540ae23bc5392e7e02fa97e0f84a3c927415a2bb9cfbcc4023865f183b5c58bf` | `27bac96d31a100b5e48f0105f1f85025f27a7824f8128088498d18819aa1e924` | R4 x1 |
| bars/BAR-ICF.md | yes | `c6ba956fe5a6d40109b2abc625a2c06c1fe6cefb069bed8d297d2c34ca3df719` | `234cbfcb1054866a2762b7a64ba580945821da4ee26a680c1581892a744a072b` | R4 x4 |
| bars/BAR-ISLB1.md | yes | `b0b3a7522a44b48ceef75ece47c1eca9c1fcaceb5ac30bceafec0451c7cef3e1` | `2b7a6aba60c54b0da5736f17f551534463085ea9db075ce4ff7d0a26d54e85ba` | R4 x2 |
| bars/BAR-ISUB1.md | yes | `02bbb1cbcacdda8931b625b8f6ad99141b014a1d69ceb87e37a5b0e84ab4e551` | `2d02100e6e8c31f8e4e3a077d2eeea7e14fb11306419d5cfdb6a6e4d3b323294` | R4 x1, R9 x2 |
| bars/BAR-ISUB3.md | yes | `ee2c5b08eb3372247f9daefecf3e7cb95701d6ed02eef2ff9ba4e98776170f9e` | `9e446955e05cd42db3757bf8d88db7a6eaf3edfac7c126c4d76857d2eb6db3bf` | R4 x1, R9 x1 |
| bars/BAR-X.md | yes | `71337399407d53a5d07c237742cb482044a42868c521e16c24adb104444cb24a` | `6159d07d27d83ef35c633b77049075eb8169775b02ddbae35f9f073ba0e40c14` | R4 x3, R10 x2 |
| bars/BAR-X2.md | yes | `a0b8db1b4da6ff08ced03841f9df1b269e846093bee4ca5865db273462ba2954` | `efe2ea65eb3aa0fa549f2ba7637b4487b35be88b90dd01d464c94ec8a3f79373` | R4 x1, R10 x1 |
| bars/BAR-X3.md | yes | `bb1f1c65637fcacc11af304a503a6231318a22122af932005832ef67bfc675db` | `bb3c5797019a747dbdd007b9596ef22e8c86c6f2a928ed3d2e9d6928ec3792d2` | R4 x14 |
| bars/NOTE-ICF-1.md | yes | `3756f72d51fc8986347f6a3bb0ba8d65660be3fe131fb4f35dc843ddf1c378c2` | `9dc6810fb40af776976e27c8b248907b26d0aad0600343678a2b949bc8718e8b` | R9 x1 |
| bars/REPORT-X3.md | yes | `c77ea8169a08abc51d73a6d59397f932fcc376399ea7d3c3d423a0073babf964` | `66e835201c59dd0b12f4008680e357e3f0090ec890e48a5b1fd7dc89c7154d83` | R1 x1, R4 x6 |
| bars/RESULT-ICF.md | yes | `adce48592021fccf99f51edc42ec1f3763a6c01c01b8738c4b0e76bbe947efc2` | `d9dd43fdd45ebd923535eb1f1f304e5972294ee55fa6af4dc4c40ab6083260f1` | R1 x3, R4 x1, R5 x2 |
| bars/run_x3.sh | yes | `49916d3c72a55366d74a47ec8252517f960f62163a4849ccd9740be08dce81e2` | `7a60e46e2b3e1c7963f95dbc6ae72d4dc0035dfb1d5156c532b1aac5de78a30a` | R1 x1, R4 x1 |
| bars/verdict_icf.py | yes | `db13175f1e03d4bf66ebaae608c88971a05008ed428faab94c5447a9f9619475` | `3df455daef4ec499f9885be968c3e539bbac9397053a9341f2567c6409ce425b` | R4 x1 |
| bars/verdict_x.py | yes | `7564dddfbe9a7bfdd83f31d5515392199a6d18b9ae14d8ba27aca508a85daf50` | `33fca20e7c9bf3b631539f153d8f6fd5c78f245c04b037f60340b56bda814cc9` | R4 x2 |
| bars/verdict_x2.py | yes | `05f95472a3b0257deb67e912bfa2c39176e0ecc3fc7485377da63a7fe990c063` | `03f5be68dd288e74ea263392c038a6e4bfdd4fa25d83020f54a36b7cad0ec204` | R4 x2 |
| bars/verdict_x3.py | yes | `e0daafbcf198c46861519421bccace8e86dc1da2ed3618550d5ede2240ab7a1f` | `11180da28df70694633b35ccde2a65596055b95940be45b791b48f4c481cd981` | R4 x1 |
| lean/ChanX.lean | yes | `7f14e8dde76893f880684f012e92caae6aca6ffec20ba2fbe1573b9f44ddb4aa` | `855f7178ed6282297283df4205774ad055202d008c4da416f0fa889f4df75f76` | R4 x1 |
| lean/IcfA2.lean | yes | `ef0279ac1479ac14cfa5962c22afdb7a22b2a23a8bac9b9241a5024aa97a26be` | `3280ef7b8a625c9bd30842db5b92f80a3d4a51d65e711fd0a12af5d0734633f0` | R4 x1 |
| referees/BLIND-ICF-1.md | yes | `2bee260dbd2f43e103b4c04371a58ca6f0042c75c7756edfc378f2a9cd272965` | `ea6da9cb516391a85702ad5671ce371ba0981dc5d90fc241cdf004b25daa23e6` | R4 x3 |
| referees/BLIND-X-1.md | yes | `fbce122e084c0619216da85050c973855e3ebf6c2cf49dfbe7d0d525da9a2353` | `06ce8b760ccfb49495e7d52492e84dde6c4814977ef26cf97c2fa251a4eaf9a9` | R4 x3, R9 x2 |
| referees/REFEREE-ICF-1.md | yes | `8e85930df9e5bcd52577638eaaa31e43a61ee5e98a5154af3d9856a15d07a13a` | `ce82a554386c9f81c3aa630f6f6ecc8278535be53556c7f5f2e7b7ac6cec3fcb` | R4 x2, R8 x2 |
| referees/REFEREE-ISLB1.md | yes | `2f3f32d2846ab3b05fed8322c67d506e3f293952edfc7cc77b4146fc5fb72613` | `3a5829cc2e2f1952535991c60ef7cb3a89fa46619413c8f4ab3f4037c9ee4487` | R4 x1, R9 x1 |
| referees/REFEREE-ISUB1.md | yes | `b1d7453d2dc12822c35b64b89745b5cab605d7ca87f3250903e2c84fcdf7acd1` | `ae6ddfa86052c9d6d8476e936cd37f1844085ec04b91acfd7e99b94200af14ab` | R4 x1 |
| referees/REFEREE-X-1.md | yes | `92eede1cd91b24358841f8716ed1673c2859964951e9fe2c152fca4b279fc776` | `39dc9dd5f5a8b9a8a561cbf97922a2230c65583473c89e2b4adb1141ce926b58` | R4 x3 |
| results/x3/replay_dec_1-10_k1.json | yes | `493d3f70d5a4f6ccd5fea118356600647f694680183a5c08406221f27391927f` | `725365014f8cd45493131fcf23986e91a21faaa3a687be54faa89c3bbdde5916` | R2 x1 |
| results/x3/replay_dec_1-2_k2.json | yes | `6ab5e35afbb8caa5d6ecf53db780230d3e5b6910ab65d193c6e22fe60e37c15f` | `76d92aea2d5ead7711e0c293b300c47d980d7ac5859f8301f9383ef0c30469f1` | R2 x1 |
| results/x3/replay_dec_2-9_k1.json | yes | `cbe2a90a61a45bad247820f9997f1dc7e074555dc53ea163dd56e77346ec2941` | `a9c7d94715c8b6519a5117a90585df5141e5f56125564c36333d30e964082ec1` | R2 x1 |
| results/x3/replay_dec_3-7_k1.json | yes | `b78c7c92bae265bfb2010d56f24c182c8cbfacbf8a6178201b4765b5fdc22371` | `bc6feaee2a2bb6297038a9fbd9261d0fac1668bd2d8bb6c204b37d36a33c4208` | R2 x1 |
| results/x3/replay_dec_5-8_k1.json | yes | `1c841d118dd37fce8bc6132ddba3abeb1640b12543ff04139d3cbacdc5b723e0` | `16ee4ca708de79f9368570cc1ba4e053988a62183de5007bc0c671aa9acff74d` | R2 x1 |
| results/x3/replay_ising_k1.json | yes | `9c3c6f7705c34e1ed468e3387b571a534201b50ad754c1c484c30c23882e0155` | `ae4248ea0e2cd2d2675041b8ae617f8a7f42a6aae7ee91c91a2e8f5bff88fd05` | R2 x1 |
| results/x3/replay_ising_k2.json | yes | `0dd4c4d8f91d4b9bdb567aecc2c195c00e1360863bb79c969b7d1c6adce03f80` | `ec3ea7f197cdb65bba5b20e68eaf3e8a30f7d728e22acee31f1c351af5bff957` | R2 x1 |
| results/x3/replay_rll12bec_1-2_k1.json | yes | `9d5124ed51ba2a2deea535451e1cd0344cf69aad69224cf25d419f0064216945` | `a7aaddaf187a6d7b05c4f632a192be8662dda9b9ba5ab05ff50dd1f494c3f651` | R2 x1 |
| results/x3/replay_rllbec_1-2_k3.json | yes | `ae0c219c2e7d638572a571f4907252c9909cb6bcfd9b33eaacf54423ffd82f67` | `f5a55ba3d3a280861811e6c8ec5d11bfb62c1fad50f8680e76811a943308c63e` | R2 x1 |
| results/x3/replay_rllbsc_1-4_k2.json | yes | `8b668dddbf5323874b53aac4353b873fbdd2e7a100aeb40e310282061e278797` | `4f2f4caea364bb19ee3d54c1d3063feace97df89f86d5ed988017a920ca6afb7` | R2 x1 |
| results/x3/replay_trapdoor_k2.json | yes | `098ecdde4842b68048c0f3127885de390864422e897054936084982326adf633` | `48f3494d6e30f54d2601c30f0136d0959f9b2d3ac0021938fc9c2f12c3eb9699` | R2 x1 |
| results/x3/replay_trapdoor_k3.json | yes | `02423a25853ccbea97bccea7e58a6a5be3d777639d408137cf53c5a0071761f3` | `d961b274bae52113a64b125f7291e5c1e943e55bb29656e31ede5ade1d7cf3f3` | R2 x1 |
| results/x3/tamper_ising_k2.json | yes | `2dbfe32bec7ec31e99e5f349b3bf4c377ca118fcbdd2b5c09de32d488e47ab42` | `afb44a743fbb319e1ca992e2e208d77950c0f1f8b5c9a8007d13ba58f428e888` | R2 x1 |
| results/x3/tamper_trapdoor_k2.json | yes | `f22aae50adb06cc8709caf1ab6bc2220301c2a8777728b169754fbac3ed5d5b5` | `7108cc6475f2356d4b8a073500d7fba12fe6adb6389368ae316521de7e36a75b` | R2 x1 |
| transcripts/icf/run_main.log | yes | `5d8672d6821fd6d4eee91ac85092b4be581232eaae0ea1312665a2c669e1c46f` | `c6f6a6ebd84939330a1614d4b1689e26187512685bcac0a0b5ac7996ab82934b` | R3b x1 |
| transcripts/ising-ceiling/build_k13.log | yes | `313927d930ff55b04fa0bec6e9f0ef9d85ecd47aaf32d5d334e43c4df123fb8a` | `c5f1738723ff78af1d79b9d40214554e40e793d7df6ce39a458c7d28553966da` | R3 x1 |
| transcripts/x3/runs_controls.log | yes | `6415a0be282e92745a6cef0c17572647da56735e286404a9a3bc952831a58c4f` | `e03e8649a0493d53c5dae3333731513034bd059fb7133d19014b53a0f6e565e6` | R3b x2 |
| transcripts/x3/runs_main.log | yes | `6661055b1480780b02b1f044472bf60dd9850c325d72354f576e96de582b3fac` | `a953d343796289060a921f220f1f92c317a896c9f5a010a2d67dab6911fc66be` | R3b x5 |

## Compressed certificates

Five certificates are shipped gzip-compressed (written with a zero time stamp, so the bytes are reproducible). The sha256 of the unpacked file equals the sha256 of the lab file; no path placeholder occurs in any certificate.

| shipped file | sha256 of the unpacked file |
|---|---|
| `certificates/dec_1-2_k2_cert.json.gz` | `01caec8aa5d7b6ce5c332deb4f7fa2a617583c389ebc0cab63d68832a97d8f27` |
| `certificates/rllbec_1-2_k3_cert.json.gz` | `618e6080f63b4ab467f0e092ff845aac3be8ac9bba1c9dff0d9b5face8a63b18` |
| `certificates/rllbsc_1-4_k2_cert.json.gz` | `a97e5452c278d29905cb09af95e4a132208796919c701186ac10a1d6a83ec01e` |
| `certificates/trapdoor_k3_cert.json.gz` | `9418b4adbf6ecd877da50457a1ef3f16f6fbc797ee6ec7d675249835db233a9c` |
| `certificates/cert_ising_k13_D40.json.gz` | `59d48237722f8e5a6630af8b33622801e09b982d66c74e3102d7e37d4175b580` |

## Redacted

Nothing.
