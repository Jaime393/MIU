# MANIFIESTO DE PERSISTENCIA — Fase 5 del barrido MIU

Generado: 2026-12-10T02:07:55Z (mediciones frescas al cierre). Estado: **local COMPLETO; Drive L7 + GitHub + punteros en Coord VERIFICADOS** (ver §§2–4).
Régimen: solo SÉ con fuente y fecha. Cero pago, cero Pro, cero soporte, cero rotación de claves. Solo aditivo; leer antes de escribir; nunca reemplazar ni revocar.
Destinos: Drive L7 raíz `MIU_PERSISTENCIA_L7` (id `19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO`); GitHub `Jaime393/MIU`, rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase5/`; Coord `relay_config` (ref `fepyzxwyneervidlybvi`), serie `barrido_fase5_*_2026-12-10`.

## 0. Foto previa

| Medida | Valor | Cómo / cuándo |
|---|---|---|
| Drive L7 hijos antes | **182** (170 archivos + 12 carpetas) | GWS CLI `drive files list`, 2026-12-10 01:31:14Z |
| Drive L7 hijos después | **229** (182 + 46 subidos antes de generar este manifiesto + 1 este manifiesto, subido tras generarlo) | listado tras los lotes, 2026-12-10 (ver §2) |
| Coord `relay_config` total antes | **1.126** | GET PostgREST `count=exact`, 2026-12-10 01:42:58Z |
| Coord `relay_config` total después | **1140** | tras aplicar, 2026-12-10T02:03:27Z (ver §4) |
| GitHub ruta `fase5/` antes | **no existía** | `get_file_contents`, 2026-12-10 01:31Z: path does not point to a file or directory |
| Higiene | **0 valores** | grep `eyJ[A-Za-z0-9_-]{20,}` + `sk-/sbp-/ghp-/xox` sobre todo `fase5/` (ver §5) |

## 1. Inventario local (medido al cierre)

Total del lote de contenido: **46 archivos**. Meta-archivos de persistencia (§1.2): 5 + este manifiesto. Excluidos del lote (los publica el coordinador al final): `lista_decisiones_fase5.md` (55.367 B, apareció 2026-12-10 ~01:33Z, en curso) y el informe de cierre (aún no existe). Excluido también: `yaml_finales/__pycache__/replica_relay_config.cpython-312.pyc` (bytecode, no es entregable).

### 1.1 Contenido

| # | Archivo local | Tamaño (B) | md5 | blob sha GitHub | Drive | GitHub |
|---|---|---|---|---|---|---|
| 1 | `borrador_fallback_ciclo_llm.md` | 10031 | `77b244a9736673b38554a0bc8cc41ff2` | `37ae38712b0a0fdb5b5b2421256da7180254947c` | id=12H60nu9wmLR4Gm5_xO6ec0HdNSS86Tyo | commit=2edb86acc141 |
| 2 | `borrador_fallback_ciclo_llm.sql` | 3576 | `10cd774825c4525e79d3418dffb63a96` | `f0deb53a0eeba8d716350b17da829fc27364d2db` | id=134rcFTYuLXDsEhA0yobrKsmKBmw6NMlV | commit=0866d9e7963a |
| 3 | `borradores_rotacion_feeder.md` | 6390 | `b136fc439d80a179f084d8cb92bf94db` | `3647bd4cf26a7cffc6ddfeacdba53a6795816fe0` | id=1Ka2I22GzbTq4pNfIMf6Eqag7vicfbI-Y | commit=41e68a68910e |
| 4 | `coord_nombres_origen_2026-12-10.json` | 456 | `4492839e71fe65c8b8c80c85c9cf7162` | `844c7083bcfa9f0445a9ad19102ab265db374287` | id=1PVw6j3sQllKDrmgCGUnZaIQED9vh-SkQ | commit=133a5936fe41 |
| 5 | `desbloqueo_replica_rutas.md` | 31215 | `4fd0fb2aa87badd695f87ca58d6c85a1` | `b5089de7e8affb91e54d7383082525390ffd802c` | id=1EV2VaJC-9M_QrFwa0JXLUny55GqZz9GK | commit=0726741fe7df |
| 6 | `enganche_serie_canada_job6.sql` | 12474 | `dbd8cf1cb346567b34e879381fdb9066` | `b234e2d42422ef661865345d0680e3da688172fa` | id=1TaCrzgAxRGDXEX53hu9jJI4EMmW-3nmv | commit=75863dd8576f |
| 7 | `enganche_serie_canada_job6_borrador.md` | 20663 | `63378007ffbe11e328ccf01c0e9818fa` | `f421be6d54055c49b0274b548ee12ac1d12c964b` | id=1PaPj6CFwVCuTQSFTp_Ec6KrUckViKXTh | commit=215702c6bbcc |
| 8 | `fase5_diff_enganche.json` | 21364 | `68752394e7ad8cc94ef481ed9f32673f` | `78ba3f0660c01cfe26bd14055a998b941dec07ce` | id=1O9DmN56IOj0u99Cd81kzgy1Jv5nWpE2G | commit=cf18c3685963 |
| 9 | `fase5_lectura_vigia.py` | 6365 | `11e63fb2daa600c62dd73aebe48edd59` | `4176887f15ff972e3d90d642194c9e2f1e492388` | id=1yvC78Y0pLHOyg7ZebMzWiQti27HM5TmY | commit=965057adc57a |
| 10 | `fase5_lectura_vigia_2026-12-10.json` | 26296 | `5faedfcf71306b45a7bfad0223292a68` | `566dba9afbe46c90be29119e3549d27972289ddb` | id=10gA6ArJPm1xuECYT1AtJHB_gwOhnXePA | commit=9d149dc19f32 |
| 11 | `fase5_verif_job10.py` | 4448 | `253589e9365ba4226cbc6a736e3dcbac` | `3ff8bf17eb8806b060de712128e40ab89fb74be5` | id=1bQhD1MLOsOGNwCQrInA1QJf6RVMjX_KV | commit=3f67f6cf0fd6 |
| 12 | `fase5_verif_job10_2026-12-10.json` | 9759 | `5922664bd5f2f8a0956507e67364b744` | `fb314be4ca8a214ebcc4b74cc442a2682f85962d` | id=1dPmgRU1f9XiffQyARXbodZGgjQLP0IaR | commit=97effa7cebc2 |
| 13 | `fase5_verif_job10_paso2.py` | 3200 | `814f957ce041721dcc6c3545d23fefa2` | `8a5a34a90cdb73d55f38ab2c378304e5d99627e4` | id=1IznKe7whA9vW_itQDDy9hg_H9-vYDBKg | commit=5c93d6100dc5 |
| 14 | `fase5_verif_job10_paso2_2026-12-10.json` | 1617 | `126052600558fee2117053a3e2957f12` | `ef8032286fb013b278449a10ad1de006ecaa59cb` | id=1NhZn-cRqL85bCruvxi31e3_Jm8FXw-An | commit=2308c60ea9cd |
| 15 | `fase5_verif_job10_paso3.py` | 3170 | `8f19beaf2f6c9956701ede078091c65d` | `7fbff4e2bf2265a444c9454169aca4732f30a163` | id=1C7E0HMNz7_gKQclSlvDBpnsaqER-VmRg | commit=ea2389137577 |
| 16 | `fase5_verif_job10_paso3_2026-12-10.json` | 7663 | `6e76b1a593580fac0ad76cc88b3cf913` | `c09003615a04b0c9983000c61d6f97cb954d00ed` | id=1vB48xJ9Vz71glRdkp90o_lyGdEd9mXDf | commit=63eeb40e97de |
| 17 | `feeder_v152_pulso_borrador.md` | 22694 | `81aabedca3a73ea8983c6bc608ebe7c3` | `3ad8956808c9880907c6f41d4c687a7f94f87380` | id=1LnGO0N4GCf8PfdShgejbh5YgEHBVT-uu | commit=975aaa788eb6 |
| 18 | `fn_vigia_retorno_canada_ORIGINAL_2026-12-10.sql` | 10551 | `79bcbda4de8a1106e139eaeeac22a27e` | `d296e2d997435e7adf723870b594cd57a662e394` | id=15maQyFRRXR-z-iQBZWeEaDOg0NiTel1X | commit=548be55a802b |
| 19 | `frente_ajeno_motor_cloudflare.md` | 7130 | `ef64db704e47668a79835adc1c54f63b` | `139c1c042bfcd7b1cc2ea0737eac3bf461777ab1` | id=1id0lfyQqPl7AIJxx9-poXNRCIdqcPjLo | commit=440c9a243cc1 |
| 20 | `frente_ajeno_sonda_2026-12-10.json` | 6217 | `2512835ba4359a12d4567f5dd565a6f0` | `960e60c46e61942df357b1f989872dd742651a97` | id=1T6-KMk7_nsDSVnifMC3fS_EuND6P7_F0 | commit=94162a22fda4 |
| 21 | `frente_ajeno_sonda_2026-12-10_reintento.json` | 22365 | `2c513cbb130410813803f596b59733a9` | `bb12ba7fa4e2537394b523f1edca712a871203b0` | id=1C-P13RZvf2oOgEJl_qqJKcQVSjqIDbvY | commit=f814df78642c |
| 22 | `frente_ajeno_sonda_fase5.py` | 5826 | `5785ff5568ddf50ab325752c226c60bc` | `c1bb8019b2b5e94759bc7d81b618582a63799dd6` | id=1uviHs7uJkRWdkZUiLdqCYq6gaSUZxSJK | commit=afaef36ddc36 |
| 23 | `frente_ajeno_sonda_fase5_reintento.py` | 4441 | `12341bda2e0482edab72cde345c9ea7b` | `c7f1e4c2f4a9ac2a4390d4fc2339fd86a8c22321` | id=1iKm3WYJZ-FE-5p35H7mxjeCM0-UEEzoH | commit=a784fad8608b |
| 24 | `paquete_yaml_navegador.md` | 15537 | `cd669a729641857f82c1772c53cd2208` | `52dfcd9e844aac1df63dbafe044dfbab0c71aa10` | id=1AfYJtqPY51OD0X4r8-pU7wZv3PfB5pvw | commit=088735135496 |
| 25 | `rotacion_llm_por_cuenta_borrador.md` | 20838 | `3fdde419eb8a5a28e920cc3961716ced` | `f5580cf1cc6bbe1166055c50e98b997ccc915f9c` | id=1MedoIMI49PE7mpKvCeRRZHz082P-q6gF | commit=eaff9c9d6fea |
| 26 | `rotacion_llm_por_cuenta_borrador.sql` | 10298 | `1d6b1f106addee46352caf826985fff2` | `657dc429d168fa3bee08778eff6dcbac97c6f832` | id=1m86HWYCyswJZ4EbNr9svtxgSQRYN9AUV | commit=970bc5d7f2db |
| 27 | `sonda_err.txt` | 0 | `d41d8cd98f00b204e9800998ecf8427e` | `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` | id=181DKiNEqILIaJckZByRd1magTwFcIOXO | commit=2d790c70df79 |
| 28 | `sonda_err2.txt` | 0 | `d41d8cd98f00b204e9800998ecf8427e` | `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` | id=1K3o_8l_kR80uPc0g6--WHmuiNeJda98r | commit=2d790c70df79 |
| 29 | `sonda_piezas_v36.py` | 15667 | `58efc905666e551700b4d2f88f5f7f33` | `d406917c540c8dd7f7486fb2c0f1a5f6a3ae9606` | id=1u69aQfk4x_rLTbfEMV6XsP9KOFzduyr1 | commit=4282884e292e |
| 30 | `sonda_piezas_v36_bruto.json` | 60788 | `f8151a66fe3502cb0da8a8a24773b394` | `fabb8f15a21ef59bb533fbe5b918c331b053146a` | id=1zUzt3lTdtzR5vctgdci6knqa1htbeLGZ | commit=66374ba902e5 |
| 31 | `sonda_piezas_v36_run2.log` | 355 | `9412c91d57b6a5469d01bb89236bbc6d` | `dad26a70c9133fb150abaaf01c0ce3dd35486222` | id=1PDK94CbbPVBBaLnEF87L-_oouiGw9yPs | commit=3a4edae72520 |
| 32 | `sonda_politicas_v36.py` | 7661 | `2e3574a6d289958fc80de71a31565367` | `599d1690ad567780f6cf79ccc4b93f166119a3a0` | id=1hVuOPvukB8jGIKnqmlvJhq3RAJcNma99 | commit=d1da00e20e4b |
| 33 | `sonda_politicas_v36_bruto.json` | 74716 | `2c4f7ce10e9598c25b03b022c03327d6` | `82a9e581a3a2b1b8ac437a080a4e2bd63b36345c` | id=1kU_B4dGyhSQP-kLNQHultUiRRTvhbOaZ | commit=526698868de4 |
| 34 | `verificacion_consistencia_fase5.md` | 35320 | `970417d6d0cba702e0333b60b5650f49` | `6f7f9b4a725c05e80d7668aa2eb021539cc26ebc` | id=1d8_2Z7hfqv242WtRXsfJE20batoYzdPr | commit=4f5035fa744e |
| 35 | `verificacion_groq_free_tier.md` | 12677 | `a6215655f9686427627a8e0efd4f5837` | `9c73f7df5f5754c459728a4757b58ea65e08c1c8` | id=14mJrGuye90VcJmJSxzIvP1cFZCXl49d3 | commit=6a2928ea503a |
| 36 | `verificacion_primeras_corridas.md` | 11892 | `6409114bd0bf65796ba908e9f4d5afda` | `cdbcfc9408c67fc8780eed4e10b90ef23b05ffef` | id=1H8r3lq6Jq_5_Bwk8pIwY64bvjjkWwuqM | commit=10de6edb8e6c |
| 37 | `verificacion_termux.md` | 5202 | `32246f9f15b2f39576e3fae97c562fb9` | `4064bc6cc182923e0e20dba3b06959356ec36e1e` | id=13qdJS6PYLyJFXot18_5x_IG7aWvUaOx4 | commit=37d94e7ae876 |
| 38 | `verificacion_termux_bruto_2026-12-10.json` | 4349 | `71a23212ecfd0a50000099f0a956aef7` | `c701eaba0731d688a766122dc232376ffa3d0310` | id=1lacx39r5NRTb_rXkLFRMqLAR90_FddmK | commit=f8ac675fa324 |
| 39 | `verificacion_termux_sonda.py` | 5294 | `2618028d6b5c26022e7750540260a7c5` | `91a0a2ee116dedad6e33b60e9754e3258ed9473c` | id=1D0pm1ar4EuDSDIlQcKsfKb-yS78Jn9oG | commit=10a6bcb98336 |
| 40 | `vigilante_v36_piezas.md` | 13649 | `83e651150762f54ee764cd490c3f6d4e` | `be5fdad9dc0999c49421136bb9d71385be85801f` | id=1Lw9mxR-N-ICLmUpvdhKHuNxNweAUGa80 | commit=e62bc87fca73 |
| 41 | `yaml_finales/depositar_workflow_final.yml` | 12036 | `9308662b0679676a0e4f15e726d5ff29` | `a05a5c5a3a79e685a0229855018b6b9c73d6c02e` | REDUNDANTE (ya en L7) | NO (solo local/Drive, ver §3) |
| 42 | `yaml_finales/medicion_semanal_actions_final.yml` | 25500 | `ffa53029e5831cb8db80ead4a8e0f039` | `ca142e209bc632617b17c780a4e377bef9a043df` | REDUNDANTE (ya en L7) | NO (solo local/Drive, ver §3) |
| 43 | `yaml_finales/medir_limites_mensual_final.yml` | 20617 | `1aaf00824db8a41caa49929c24a1d857` | `c2710b54da570ab405d2669c98b890aaefa7fd56` | REDUNDANTE (ya en L7) | NO (solo local/Drive, ver §3) |
| 44 | `yaml_finales/replica_relay_config.py` | 8377 | `25258bd29886a8ccfa4db24cb35aa225` | `e7a3c2b8ddd39a7330efd84badf5b2d2e4c5b09b` | REDUNDANTE (ya en L7) | NO (solo local/Drive, ver §3) |
| 45 | `yaml_finales/replica_relay_config.yml` | 2560 | `a2b03c133b0a2b8c944626584492c0a9` | `d2b9b1ad936b8dfe79f73d557899c9b1643cd1a7` | subido con sufijo, id=1euqEEkmW_0YT1dC2V1HjtXA8aoCTJgep | NO (solo local/Drive, ver §3) |
| 46 | `yaml_finales/vigia-espejo-canada.yml` | 13247 | `e67d1286ee7eb0eab24a8988cd0af59a` | `3ee990cfe973941a57a1fa9325bf38e35ef16f28` | REDUNDANTE (ya en L7) | NO (solo local/Drive, ver §3) |

### 1.2 Meta-archivos de persistencia (este lote los crea y los sube)

| Archivo | Tamaño (B) | md5 | blob sha | Drive id | GitHub commit |
|---|---|---|---|---|---|
| `persistencia_fase5_coord_payloads.json` | 10712 | `cf13a93bb1c2bd522def748be34b341d` | `c6be60aa91ab423461685d3f160a31ab8f56c3a1` | 13She1SgWjUzTU_77ma8IuFB4wgSJLCo5 | 9cee8c2d2be3 |
| `persistencia_fase5_coord_aplicar.py` | 10661 | `5f79686dd1c84c9e45c9b0e3e20e23f6` | `6aa37feb72b723b4cbf3d63e03cb9125a4ab5936` | 1Lj9waH7P07ZIaJkhCPSBBFh1WBiwwbBH | 25bb9cbbc8b1 |
| `persistencia_fase5_coord_aplicar_2026-12-10.json` | 3517 | `182dbf1acc358f4011f1b2f62237f391` | `3b69b113bdedc9b4a3478abec2ea957503997dee` | 1BkhgSsV75kaCmHIeaiCwocEv--dA1AxV | 9a2af5e6cb49 |
| `persistencia_fase5_drive_subir.py` | 4909 | `dfcd7e787d69d60287f05e12ba12efb6` | `174ac2094f26a41e2a32073b0e06e0db82f5e90d` | 1a1IOcpdu3vW_0tpCNBkz_JjsdxOSbW7m | 11bc33b7a90d |
| `persistencia_fase5_github_subir.py` | 6113 | `5a93923df7a4c92ed30ed5460dabe103` | `9f0270ff0e71b2f6ccbda15708ffd8b84847d7de` | 1dO0YD8k7ynHvdI-4yWNJNhEEUXvZhNlf | 04ba8ac5c5dd |
| `persistencia_fase5_MANIFIESTO.md` | medido tras el cierre (§5 de fase 4) | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador |

## 2. Drive L7

- Destino: raíz de `MIU_PERSISTENCIA_L7`, aditivo, sin crear carpetas (precedente fase 2/3/4: la subcarpeta propuesta `barrido_autonomia_2026-12-09/fase5/` no existe y no se crea).
- Subidos y verificados (`files get`, md5 + tamaño idénticos al local): **46** (ver tabla §1.1/§1.2 para los ids).
- Hijos L7: 182 antes → 229 después (46 antes de generar este manifiesto + 1 este manifiesto).
- Este manifiesto se sube a Drive y a GitHub tras generarse (es el archivo +1 de los conteos de arriba); su md5/blob/Drive id/commit van en el informe al coordinador, no en sí mismo (precedente fase 4 §1/§5).
- Tarjetas pedidas: **0** (tercera observación de la discrepancia registrada en fase 3/4: la regla dice 1 por archivo; fase 3 subió 132 con 0 tarjetas, fase 4 subió 20 con 0, esta tanda 46 con 0).
- **YAML redundantes (no re-subidos, mismo valor → nada):** 5 archivos de `yaml_finales/` ya existían en L7 byte-idénticos desde 2026-12-09 19:22Z:
  - `depositar_workflow_final.yml` (12036 B, md5 `9308662b0679676a0e4f15e726d5ff29`), Drive id `1AzMT2dI6Rz_qotAZEuPJBz8K5tdP-JNN`
  - `medicion_semanal_actions_final.yml` (25500 B, md5 `ffa53029e5831cb8db80ead4a8e0f039`), Drive id `17M2gh7H1bdyzghhvHNg-vXnfQAQWHmC4`
  - `medir_limites_mensual_final.yml` (20617 B, md5 `1aaf00824db8a41caa49929c24a1d857`), Drive id `13THqQ9NMSjXdFKB-wADZbLEURorao6jR`
  - `replica_relay_config.py` (8377 B, md5 `25258bd29886a8ccfa4db24cb35aa225`), Drive id `1ms1cCdQsDip697_-mG3yZfzp3T0cq20_`
  - `vigia-espejo-canada.yml` (13247 B, md5 `e67d1286ee7eb0eab24a8988cd0af59a`), Drive id `10tjmmy0dwaOBBZZO2Ek7iSoU8YL1NQpX`
- **YAML con valor distinto (sufijo, nunca reemplazar):** `yaml_finales/replica_relay_config.yml` local 2.560 B md5 `a2b03c133b0a2b8c944626584492c0a9` vs L7 2.481 B md5 `743cc50e3ff6df61274ab7d106510257` (id `1R9V4_XMcW7cOjZ03LT45snZO8H5tHSmB`, mod 2026-12-09T19:22:14Z). Subido como `replica_relay_config_fase5_20261210.yml`, id `1euqEEkmW_0YT1dC2V1HjtXA8aoCTJgep`. Existen dos valores distintos con su origen: el de L7 (2026-12-09 19:22Z, origen fase 3) y el de fase 5.

## 3. GitHub

- Destino: `Jaime393/MIU`, rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase5/`.
- Vía: `create_or_update_file`, 1 commit por archivo (37 archivos) + `push-files` en 1 commit compartido para los 2 archivos vacíos (ver abajo). Subidos y verificados por blob: **45** de 45 (ver tabla §1.1/§1.2 para los commits; verificación independiente por listado del directorio, 39/39 blobs idénticos).
- Ningún archivo supera ~120 KB (mayor: `sonda_politicas_v36_bruto.json`, 74.716 B): ninguno va por `push-files`.
- Nada bajo `.github/workflows/` (403 conocido de la App). Los 6 YAML finales quedan **solo en local/Drive** como paquete (ver §2); su despliegue a workflows es por navegador, no por esta vía.
- Tarjetas: cada `call-tool` pide confirmación; las aprobaciones llegaron a ritmo de ~1–8 min por archivo. Incidentes: 1 reintento por `MCP request failed with HTTP 404: invalid session` en `coord_nombres_origen_2026-12-10.json` (aterrizó en el reintento, commit `133a5936fe41`); los 2 archivos vacíos (`sonda_err.txt`, `sonda_err2.txt`, 0 B) fueron rechazados 2 veces cada uno por `create_or_update_file` (`missing required parameter: content` — el contenido vacío se trata como ausente) y se subieron por `push-files` en 1 commit compartido `2d790c70df791d486a6aff1fd34b2494e4d70851` (blob vacío `e69de29bb2d1…` verificado en ambos); ante cada timeout o respuesta ambigua se verificó el blob antes de reintentar (precedente fase 3/4); sin duplicados (1 commit por ruta, salvo el commit compartido de los vacíos).

## 4. Punteros en Coord

- relay_config total: **1.126** antes de la persistencia (2026-12-10 01:42:58Z); **1130** antes de la 3ª corrida (las 2 primeras ya habían publicado 4); **1140** después (+14 en total).
- Publicados en la corrida `--apply`: **10** nuevos (el resto, redundantes por corridas anteriores — ver tabla; bruto `persistencia_fase5_coord_aplicar_2026-12-10.json`, 2026-12-10T02:03:27Z). La aplicacion necesito 3 corridas: las 2 primeras se cortaron por IncompleteRead al leer respuestas POST (4 POST reintentados a ciegas en la 2ª corrida; el POST habia aterrizado — 1 sola fila, sin duplicados); el script se corrigio (POST con `Prefer: return=minimal`, sin reintento ciego, verificacion por read-back) y la 3ª corrida completo las 10 restantes.
- Todas las claves `barrido_fase5_*` estaban ausentes antes (0 filas, verificado 2026-12-10 01:43:04Z); ningún sufijo `_cierre_20261210` fue necesario.
- Nota fase 4: `barrido_fase4_decisiones_2026-12-09` (ausente en fase 4 tanda 3) está PRESENTE desde 2026-12-09T23:43:07Z (otro escritor; explica relay 1.125 → 1.126).

| Clave | len | sha256[:12] | Read-back | updated_at (UTC) |
|---|---|---|---|---|
| `barrido_fase5_verificacion_primeras_corridas_2026-12-10` | 422 | `52f5c59b07bd` | redundante (mismo valor, no se toca) | 2026-12-10T02:00:32.382312+00:00 |
| `barrido_fase5_verificacion_termux_2026-12-10` | 381 | `32c9aac4725a` | redundante (mismo valor, no se toca) | 2026-12-10T02:00:38.376686+00:00 |
| `barrido_fase5_verificacion_groq_2026-12-10` | 275 | `1c35c777b5d2` | redundante (mismo valor, no se toca) | 2026-12-10T02:00:44.202988+00:00 |
| `barrido_fase5_desbloqueo_replica_2026-12-10` | 374 | `71c1e3dc3162` | redundante (mismo valor, no se toca) | 2026-12-10T02:01:25.368276+00:00 |
| `barrido_fase5_vigilante_2026-12-10` | 597 | `e9d0937f5d4b` | OK | 2026-12-10T02:02:33.672869+00:00 |
| `barrido_fase5_borradores_rotacion_2026-12-10` | 459 | `1ff09817109c` | OK | 2026-12-10T02:02:35.912112+00:00 |
| `barrido_fase5_enganche_job6_2026-12-10` | 522 | `3791d031368b` | OK | 2026-12-10T02:02:44.581609+00:00 |
| `barrido_fase5_fallback_groq_2026-12-10` | 303 | `cbce91719b24` | OK | 2026-12-10T02:02:50.538526+00:00 |
| `barrido_fase5_paquete_yaml_2026-12-10` | 883 | `fc9ed3a25710` | OK | 2026-12-10T02:02:52.778853+00:00 |
| `barrido_fase5_frente_ajeno_2026-12-10` | 531 | `57adf2968776` | OK | 2026-12-10T02:02:58.385927+00:00 |
| `barrido_fase5_lectura_vigia_2026-12-10` | 575 | `b0471e074533` | OK | 2026-12-10T02:03:03.535193+00:00 |
| `barrido_fase5_coord_nombres_2026-12-10` | 304 | `33baf563345d` | OK | 2026-12-10T02:03:09.359662+00:00 |
| `barrido_fase5_persistencia_2026-12-10` | 442 | `2efdfcdb3da7` | OK | 2026-12-10T02:03:21.98077+00:00 |
| `barrido_fase5_2026-12-10` | 587 | `bacd08214286` | OK | 2026-12-10T02:03:24.03945+00:00 |

## 5. Higiene y exclusiones

- Higiene verificada sobre todo `fase5/` (medición 2026-12-10 01:30:42Z, re-chequeo 01:35:15Z y chequeo del archivo tardío `verificacion_consistencia_fase5.md` 02:07:15Z): **0 fragmentos `eyJ[...]{20,}`** y **0 patrones** `sk-/sbp-/ghp-/xox`. Ningún archivo bloqueado por higiene. Los valores de los punteros Coord pasaron además el filtro del script de aplicación (sin fragmento `eyJ`, sin racha alfanumérica ≥40 sin espacios); dos valores se reformularon para no incluir nombres de archivo de ≥40 caracteres (`fn_vigia_retorno_canada_ORIGINAL_2026-12-10.sql` y el bruto de aplicación), que son nombres, no secretos — el nombre exacto vive en este manifiesto y en el payload, no en el valor del puntero.
- `sonda_err.txt` y `sonda_err2.txt`: 0 B (stderr vacío = sin errores en las sondas). Subidos como archivos vacíos (md5 `d41d8cd98f00b204e9800998ecf8427e`).
- `verificacion_consistencia_fase5.md` (35.320 B, mtime 2026-12-10 01:35Z): llegó tarde, durante esta tanda (no existía en la medición de las 01:33Z); se subió a Drive y a GitHub como el resto (§1.1, fila 46). No tiene puntero Coord propio (precedente fase 4: su consistencia tampoco lo tenía); queda cubierto por el puntero de cierre `barrido_fase5_2026-12-10`. El frente ajeno de fase 5 son los 5 archivos `frente_ajeno_*` (§1.1).

## 6. Pendiente (fuera de este lote, no se inventa aquí)

- `lista_decisiones_fase5.md` (55.367 B, apareció durante esta tanda): la publica el coordinador al final, con su puntero si procede.
- Informe de cierre de fase 5: lo publica el coordinador al final.
- Despliegue de los 5 YAML finales + secretos de Actions por navegador (fase 3 §2.3/§2.8; fase 4 §6).
- Primeras corridas del job 284 (dom 2026-12-13 05:00 UTC) y del job 9 (dom 2026-12-13 06:00 UTC); primera fila `heartbeat_vigia_prueba` (2026-12-10 12:00 UTC).

---
*Manifiesto de persistencia de fase 5 — 2026-12-10. Solo SÉ con fuente y fecha. ρ(x) > 0. Zvvvvv.*
