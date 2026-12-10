# MANIFIESTO DE PERSISTENCIA — Fase 8 del barrido MIU

Generado: 2026-12-10T20:07:29Z (mediciones frescas al cierre). Estado: **local COMPLETO; Drive L7 + GitHub + punteros en Coord VERIFICADOS** (ver §§2–4).
Régimen: solo SÉ con fuente y fecha. Cero pago, cero Pro, cero soporte, cero rotación de claves. Solo aditivo; leer antes de escribir; nunca reemplazar ni revocar.
Destinos: Drive L7 raíz `MIU_PERSISTENCIA_L7` (id `19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO`); GitHub `Jaime393/MIU`, rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase8/`; Coord `relay_config` (ref `fepyzxwyneervidlybvi`), serie `barrido_fase8_*_2026-12-10`.

## 0. Foto previa

| Medida | Valor | Cómo / cuándo |
|---|---|---|
| Drive L7 hijos antes | **354** | GWS CLI `drive files list`, 2026-12-10 |
| Drive L7 hijos después | **396** (354 + 42 del lote de contenido; los meta-archivos §1.2 suman aparte, ver §2) | listado tras los lotes, 2026-12-10 (ver §2) |
| Coord `relay_config` total antes | **1210** | GET PostgREST `count=exact`, dry-run + aplicar 2026-12-10 |
| Coord `relay_config` total después | **1259** (+49 en la ventana; 11 propios + resto de otro escritor, ver §4) | verificación independiente tras aplicar, 2026-12-10 (ver §4) |
| GitHub ruta `fase8/` antes | **no existía** | `get_file_contents`, 2026-12-10: path does not point to a file or directory |
| Higiene | **0 valores** | escaneo de `eyJ[…]` + token Telegram + `sbp-/sk-/ghp-/gsk-/AIza/xoxb/AKIA/Bearer` sobre los 42 archivos del lote y los meta-archivos (ver §5) |

## 1. Inventario local (medido al cierre)

Total del lote de contenido: **42 archivos, 348784 B**. Meta-archivos de persistencia (§1.2): 20 + este manifiesto + el meta-log (ver §1.2). Excluidos del lote (los publica el coordinador al final): `lista_decisiones_fase8.md` (aún no existe; la escribe el coordinador) e `informe_ejecucion_fase8_2026-12-10.md` (aún no existe; lo escribe el coordinador). Excluidos también: `__pycache__/*.pyc` (2 archivos, bytecode de `re_diagnostico_canada_sonda.py` y `verif_jobs264_231_2026-12-11.py`) y archivos vacíos (no hay ninguno en el lote). **Archivo tardío (§7):** `verificacion_consistencia_fase8.md` (46.039 B) apareció a las 19:31:47Z, tras el cierre del lote; se persistió aparte en los tres almacenes (ver §7). `lista_decisiones_fase8.md` apareció a las 19:26:33Z (160.160 B) y sigue excluida: la publica el coordinador.

### 1.1 Contenido

| # | Archivo local | Tamaño (B) | md5 | blob sha GitHub | Drive | GitHub |
|---|---|---|---|---|---|---|
| 1 | `b3_fallback_gpt_oss_20b.sql` | 4015 | `de1c7bf80446bacf8afff94698ed64d7` | `85c423280b1ab890d144d4d5ebf674b1f9588451` | id=1yq3mXdLCwe43KpzmwWdT3CRE5f7HoOx0 | commit=82b485ec1249d17b35bdf83f93d13e9f6b8991dc |
| 2 | `fase8_baseline_job12.py` | 3740 | `96edd46ca88e63a02da9a50dbebd9e74` | `6787d89f5f41e8080da653ece09484b30c84ed81` | id=1hA6jnVJ0-lr4roDJOtyxO9ydJlzDUmoK | commit=6ea17d78c2709ce5f10f2b284e1b36174a1c63df |
| 3 | `fase8_baseline_job12_2026-12-10.json` | 6288 | `2c15fc5f13d714bc7d3a8cccd7a9cd8b` | `48c77126eba9abe03b66f819483b5ab1ce0e6176` | id=14PIOhLv1DK_SL9FdDYIs2LayUFAD2R1z | commit=a00d7a0cec2c32b39192dd88c43306972a585e69 |
| 4 | `fase8_fn_vigia_sonda_canada_2026-12-10.json` | 677 | `1b42aecbd784407c47507faf3329020c` | `9a1664a34fd288546d840b7b4d848a9afbc41e64` | id=10tz7dQJF_BtPw6xJFHhNcW-8P4p27OdT | commit=8495cf55a18d9c6aeffbd78071dff6a83c1d7951 |
| 5 | `fase8_job12_basal.py` | 2911 | `08ca9c82a1d71b4f3f5a3f13822276c1` | `34076c6ea56985cb0013a029c3abe6477b521739` | id=1Yuc36K66PcN2H6Zp6KQvGvJ3mJHK4e6n | commit=8581e80c2bcded2448dcbbcc0d8c78fd75f59a07 |
| 6 | `fase8_job12_basal_2026-12-10.json` | 1162 | `ee4d98e8a396b22d0f0b2668c59ae7bd` | `334078b11392dd218855cd2f55c735724ae9f9b6` | id=1Srb7TyzMkt1EuhMThMlOPmyESxRJ0Ks6 | commit=64cb1620387cd2533aee2b6312fc4a74b596fa1d |
| 7 | `fase8_job12_funcion.py` | 3231 | `0e8bbe77cd515d1fbc255a2a4542f223` | `2d7d6ee105c706f23e3ae90e438bc9b94aca3339` | id=1CamB9cfxnBVA1xDuEtQagydXV4Np4zoC | commit=c835a6db524a6d23ac990130b1b0c40fa754a2fb |
| 8 | `fase8_job12_funcion_2026-12-10.json` | 8376 | `9991f3642e1f0b43d9938651f0b0d1f8` | `5d2e728ef9ac0a791f78c93b0a2dad67f0d7ae15` | id=1k3IbY8BBTnBFwU49252CTQBiQkLHGFrL | commit=75c1b751073b54b5974d593f28f7ff03e41d061e |
| 9 | `fase8_prep_jobs9_11.py` | 4396 | `a98305a081f1f581184d5b8077dc3eb1` | `74da340eee6b77abbd1586d82a91aa4a08de4ffd` | id=1Cmy22pn9T_zW6jXP4t1cMMJ_73nUS_CJ | commit=563aa141e0338cb0111dc02d5a2b152083562d80 |
| 10 | `fase8_prep_jobs9_11_2026-12-10.json` | 3646 | `9e9be2e4ae082a595c65d79dae3e0758` | `7a34e868ae5ddc1011e3a13f611aa9b37ce94bd0` | id=12h7XqU4OMna2nPooQqlUCx6sFG9d51Yb | commit=9600b3545581ab87c260c77197b857ee8730b6ef |
| 11 | `fase8_relay_diff.py` | 3385 | `faa556902ac4c17f497bd96656c9288b` | `083a7fdb99643edeff02dc0654574515160962d8` | id=1WViS8grfmk15ijR-3TGdGO5JrNlWL--P | commit=63bf55cb21fc20ac3771d384a1e457f8c7238337 |
| 12 | `fase8_relay_diff_2026-12-10.json` | 11542 | `f8daafa22ada09fad10cd6e241a3e4cb` | `693bf2c1ae0aeb112fadeaeed84ccedb9923822d` | id=1gC1Qc-fVKDKg52lTEqdfyQ1XliLHV8NN | commit=33b8e1b45d1a8c39b5d83e9264c6be6c724e2761 |
| 13 | `fase8_reverificacion_2026-12-10.json` | 6082 | `722ee12b277f6f2d0bc7c4c744a7fca8` | `524e270a7a120280324f2abe99a20ff8ced5d728` | id=1OXL-volyRFKB4xhq-u7_6rJkhB04D1JK | commit=b0c845baaf3a72dee9aecb5d0c3c4b7447f7084a |
| 14 | `fase8_sonda_canada_vigia.py` | 13185 | `0c984957fa6ce34be245941996841d6b` | `207547ffd91420125c8b74a328830d14ee5b915f` | id=11SUQJas_mve2xrqxOS_1NxDaz5fMEc48 | commit=9adac90d270610367e40621dda105f498527b2b6 |
| 15 | `fase8_sonda_canada_vigia_2026-12-10.json` | 18617 | `ff2ef6d830eb8b8069357898853f74be` | `e59122b42ab9bf30d600eb677ab9ee1e1cf39d6f` | id=13YsNh20TNuStTs7akDKdO9PZyPGSCucp | commit=cdba560f60fef38e57d39ab93cdbaed630e46172 |
| 16 | `fase8_sonda_complemento2_2026-12-10.json` | 3289 | `1cec8d32b58bcf3f6037a2215ee9bf6b` | `13dab0bbfa53ad08af1fea78d191775fa05e3e4d` | id=1aqc3DD-mE21VFvbfaA4uwq9hCrHLG5hI | commit=bdcceda2c5b21969fb925e8f841cf3cff7df4e30 |
| 17 | `fase8_sonda_complemento3_2026-12-10.json` | 1053 | `b20f145cea52163c1849acccece58a03` | `67b04072eaee086985e0b3ede23c92576ea0501e` | id=1Tj4gpm1nojIMeui_9zuWqyVhgUxbF4Xl | commit=6ab260b71a9230b79739c715ad7394b63267fa86 |
| 18 | `fase8_sonda_complemento_2026-12-10.json` | 1085 | `02116f86d4e4f69c259bb5c37aec9434` | `54a3e496148b6aa3bce2f4e540d79aac9143cb47` | id=1QLMKSO8IhGijDhoOpMtMUeCe0Klg06Ra | commit=372ef2c09b7d66e22013019c02fb4d906a68609c |
| 19 | `fase8_sonda_lote1830.py` | 2914 | `84070abc397b4e7cc13f7760d67071c1` | `a52a2aa123c0175f075f998ed83a814a8a82ac31` | id=1RSiV-mh5UlPc3_Eig3RmIewoVMvhzr-j | commit=f003d4072825167c8571f03f46ab7a3efa047d48 |
| 20 | `fase8_sonda_lote1830_2026-12-10.json` | 944 | `cbd73253c6408b6f1838df3cf75e6762` | `3081268575948bd85feb903e7ea92856d72a7be5` | id=1j-Ij1r0QsjvAUS8ZQX_FHErpWyzrtODX | commit=cc07471e3035491346be818cfe5723a15b8ee2ba |
| 21 | `fase8_sonda_lote1830_verif_2026-12-10.json` | 541 | `0efb70af9a6b13cf755b74351ba21756` | `8fb42b75f635a98dbc5e10f232d55de6017ac2df` | id=1oF12EQcJqwRZqvzws0PAUNmosDZO9YhC | commit=ca276279071359c861a912b9af91da783bd94f71 |
| 22 | `fase8_verif_job10_4ta.py` | 5312 | `d7c894d8f149992716729faae111fc95` | `5bf3320e58e57d71ae0cf3177eb990cacdbbdd48` | id=1OH_maXGEB8X2gVIg2li6jNc2Yxze7byx | commit=6c1cd5a2295c73675fbd90e0e62acdf1ecbd87b2 |
| 23 | `fase8_verif_job10_4ta_2026-12-10.json` | 6833 | `a1837c4c80babd68ebf11f97f01d50f2` | `01ded2d35cb93523d624b5c7f937786c9c2dfffe` | id=1iD4sNum5GG5RZKueYsgW6njTuKJzR3kD | commit=f309d1ac42fafb901be6450fa2cfbb283ad01846 |
| 24 | `fase8_verif_job10_correccion.py` | 5212 | `8ae720a9c58661831be443ab4548bff1` | `5a7d9ebcc3022606434fabb8680d12f371bebb13` | id=1c-igz0sgfRSsRb7yQ7fDD5iLXcNFcwzL | commit=3dbbd0ec68a7011c43165eef4fa2f3efd0ad3de2 |
| 25 | `fase8_verif_job10_correccion_2026-12-10.json` | 27478 | `a3e8d1eea37a3a61801057ed79dc478a` | `394daa3520f18bc5494f7f071372edfad5f10f9c` | id=13Mpr12_RZ5AgXAtwnNmcA5frUvDYOWu8 | commit=e0e8fb8321ffa84a088df2c42c671a6df187548c |
| 26 | `fase8_verif_job12_1800.py` | 3342 | `9be5fe9279b39c132cfcad7662238a9c` | `cfbc197488a3992a4b616c7452d6f85bfe36f044` | id=17TvxvQRxzkEu4UDfVuGrJjNLql965gSJ | commit=182b523d909887baa22f34fcef8ee38fc186ef63 |
| 27 | `fase8_verif_job12_1800_2026-12-10.json` | 3107 | `64073ccaddce1e7c0c0bce3fa3b0e1fb` | `0e88ebd18367d843ecaa17484fe39ba3e95e35e9` | id=17-Vg2lFKRrAdvBmwbDJ52--6gU9EDGyL | commit=2589ddf29badcc0c08149ca1a1426c2208937a1b |
| 28 | `preparacion_a12_c5_duplicados_d2_2026-12-10.md` | 38484 | `99c7cd2cce2d3d672397793daeeda9bb` | `0aee900a4d8f1c21e34bc0cb52a2a55b4aaa7ab5` | id=1sMcpsRUyKBb8Cx_FrA2qA3oB5_L7CLiM | commit=7f7489d8232ffba2a79ac6921340b78aff5f789d |
| 29 | `re_diagnostico_canada_relay_probe_2026-12-10.json` | 44 | `7193ea7641dbb16edf3defae5c1e8edc` | `096fd451d128dda1e81b5c1a13e92c87865f2381` | id=1XwfULBwk-p4EduwfEk53dvcT7OJrce_G | commit=88e5ff063d32631424a785ccac80af515df17e87 |
| 30 | `re_diagnostico_canada_sonda.py` | 18024 | `ac477d81a30f870cea9559f6aa21550c` | `ca309a5564afefa79f064fc6f0d58f3e4d5ed04a` | id=1mhi526Uk62cx_LGE-Nh861ElfgtDsdbc | commit=aaa7d68e52f31da8033057b43140afdcc1f33102 |
| 31 | `re_diagnostico_canada_sonda1_2026-12-10.json` | 12425 | `36fe1c08d89088171dec83b3b97f938f` | `1a4d64552259fc17c5ca45d892b4e691cb2d98c6` | id=1QbT8HPdDa8DnMoxxgzYON5hSvY56BdvQ | commit=be3985a72c07fe8ba8029473dfd3d0251162f958 |
| 32 | `re_diagnostico_canada_sonda2_2026-12-10.json` | 14875 | `6150dfe8be497c6579940f8168b95657` | `00bafe39defea350c91662600a5cc63760b2cd26` | id=1O4Q5M-n1GQa-oKiTEAZSD1ZYG7O46MUt | commit=9d64903ec88c1298063a4222a19346503f03f417 |
| 33 | `re_diagnostico_canada_viva_2026-12-10.md` | 19507 | `a4a5e69d17c4e3daee49544520d92529` | `fdf0a62c638a18bf9c62f90f379fa6079ecc1e08` | id=1fsqsZyHMCLnirQAb3tcLkZiv6Xx6NfqO | commit=18abe16d272a204a7186fc16e2ea9f69b0f19dad |
| 34 | `reparacion_ciclo_llm_vias_sql_2026-12-10.md` | 29524 | `698664ef58c085452587e15da6a0d286` | `e12dfe02bb197fbb484f4afdb6c97467c5302cdb` | id=1PIHlVSbrN7OTJ_CfDy8IW9LEovDIDEpd | commit=30c600ab5a8ffca6d88c63c3a5cde5745c50f2a3 |
| 35 | `rollback_fn_ciclo_llm_original.sql` | 2665 | `03a0c2b76a0af40adcf24ab18624fec4` | `6fcf299461bfd11e169d895d8bdc7dcd3a838625` | id=1-DkruzGMp1FNpnm3bdso1EMrK0rAsak3 | commit=88712a77ce9b91450ddf663f30f8e6020a9da1dc |
| 36 | `verif_jobs264_231_2026-12-11.py` | 8333 | `fbda8b40f830d3cfd9e5dc14b6481ef9` | `798ccbc48f5bda0fb4c76da4d237ee6201edf6b4` | id=1ThMUGKIxfUwOC4dxm45kHFCY_m2s5bhF | commit=a3a0520b5064719736d7e44e574765b6116ad26e |
| 37 | `via1_diagnosticar_venice.sql` | 8183 | `4d63ba15db330f9e7a74da0f5267df46` | `f75efa6e19fd16b691999c54ce2e5cb4a8042665` | id=1Wx7v2YaNHrp1uch6-MdupdVOHRxaYMVE | commit=a53ff7c5ad161b16f69f0c9d471704a153ab0636 |
| 38 | `via2_caida_http_groq.sql` | 5994 | `1a574cf3d7a1f6536e984d25d426f919` | `301d862db3bf9cd94c146c5914601496d7b0dc56` | id=12eeSOQBMx_vFTL2Z88V_x8davnJQR87h | commit=16c8686226be428c72a6bcbdef584f97af0832e9 |
| 39 | `via2_prueba_pgnet.sql` | 3766 | `d6a97d6af12f9ebd7109622de831f3e1` | `996feecb45a19942f80363fee598e9e06f2b9a14` | id=1GN-A2ELPA4l29RrlSpj0u6IK3O5oH6zf | commit=ce83d7fd51bf0a79ddffeeff713bf3b13493459c |
| 40 | `via2b_maquina_estados.sql` | 7818 | `b5f46776e7ae9f55ddddf96fa3810d4a` | `d925ffcd879c79255a7ef7009e3f6b6ce3523242` | id=1xkJC-K6q4XHWaH07gkGG86iBDtscUDhm | commit=73c68f9a93f5947f3c58ecf0b9af1a85dca23973 |
| 41 | `via3_invertir_preferencia.sql` | 4520 | `c5bd721180a079c6bb6613ceb127601c` | `ad9d40dd4c3a699cf1131a35d39ee8a29d01fde1` | id=1wXTFuismV72FAVeT6ZF-bgqbHlSwzMFH | commit=9a9b37c1ff8bad89b78e70764c07948ea3bab10a |
| 42 | `vigilancia_job10_job12_groq_2026-12-10.md` | 22259 | `59b3ce226a6b4d260b4252340e2e8c24` | `54205df05f30065d55023edcf36c44680c97daee` | id=16X4o2n6WZ41I31dunwfTQaQX_PgJWKGO | commit=b2eee1e930c6b2642423391c24cb1689fb949be3 |

Total del lote: **348784 B en 42 archivos**.

### 1.2 Meta-archivos de persistencia (este lote los crea y los sube)

| Archivo | Tamaño (B) | md5 | blob sha | Drive id | GitHub commit |
|---|---|---|---|---|---|
| `persistencia_fase8_higiene.py` | 4078 | `24fa37812d022e7346fa3edd8eead07c` | `794a8db54bab4c6d7d9d87c649482dec8de2a842` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_higiene_2026-12-10.json` | 6600 | `56cb489397351e65679a7b86f1232718` | `cb2d4f907a1520982199d276d6ff9e2b1565b4e1` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_drive_listar.py` | 1896 | `bccbf21c9f00daa5a75e44d16ac83b19` | `8eb67dbee15c2c37ca8dd8ed15030c4d90d1f1fb` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_drive_subir.py` | 5378 | `4a3d66d133ea03acdebab2223f25d840` | `baf445aeeb48c296a71045022d19a8c73cdeb830` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_drive_log_2026-12-10.jsonl` | 22308 | `db81252db1fbf9c7b6f3cd648972b97f` | `77623f6599c06a688b3826bf55fc89e315d8ff9a` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_drive_antes_2026-12-10.json` | 53147 | `1bacb02ea2a6557a4ec0bc20a012d1cd` | `c9ec0627e626374e0f10b3d2b4eb0860227d4d48` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_drive_despues_2026-12-10.json` | 59507 | `d73d8a3dea55802619711112f3f043f3` | `13d0a5a9f699b9e209924fa1fb5355f398bce2aa` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_github_subir.py` | 6413 | `057a330607c9636d31d106f33e06e9b9` | `3c556b6f60e46a496eca9e3fe9e5dd0c3e0b9a6b` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_github_log_2026-12-10.jsonl` | 9930 | `d0248020ebdfb8cbf4c41eb00468c2f9` | `bed75adaadf32a6b1488b6691e084480e7cc6e1f` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_github_verif.py` | 4840 | `fbad8d836cdf5a2f77886d44de3fea78` | `1a5edee9d6c6cac7f924d7ef5b564fbb81cc721a` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_github_verif_2026-12-10.json` | 12852 | `0ca29695979ab830b8daedb5bdb4f240` | `4bf8f0f1af09100765c7c2dc0f4ab58c1fc60c74` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_coord_generar.py` | 5041 | `a19a89a5d00b02ff890b483ffd510ca5` | `4287f9dee387f64236e4349daddcef612056353a` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_coord_payloads.json` | 6131 | `d43c994e206f100486bf274def82f65a` | `4ec00a2bfe7f465ddaff468bfaa724d2510229ad` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_coord_aplicar.py` | 13222 | `b7584c9cb624e8dc053af01954a27e0d` | `5461ec91798e2ceb4ed694aa0b9b8039f877cfb1` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_coord_aplicar_2026-12-10.json` | 2867 | `b634e6b72a596ea857145c477a9668ec` | `ac342c5cd8ca411c4f746224dfc8e72a5a3179d0` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_coord_verif.py` | 3504 | `7d813403bbe8aef6ac343d1f09582d8d` | `65f4863df457aef91c7710c4ece97c38b8f7d9a6` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_coord_verif_2026-12-10.json` | 2894 | `6bb68a0a7e3fcbb2767344e78a3a115a` | `7ee816534e5f87f9bf69d2b0e73a673d4b3f143b` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_manifiesto_generar.py` | 13495 | `807225333abad6c2b10fc36a88863080` | `7308f92ec036c0f487a627a10af076b655e0723a` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_meta_subir.py` | 8083 | `de1a0b6c12366a6eb7d17a3913fd7d19` | `b22f121a516924f22d8585756a02cef0cf000286` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |
| `persistencia_fase8_MANIFIESTO.md` | medido tras el cierre (ver informe al coordinador) | ver informe al coordinador | ver informe al coordinador | (ver §2/§3: se sube tras generarlo) | (ver §3) |
| `persistencia_fase8_meta_log_2026-12-10.jsonl` | medido al cierre de la subida de metas | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador |

## 2. Drive L7

- Destino: raíz de `MIU_PERSISTENCIA_L7`, aditivo, sin crear carpetas (precedente fases 2–7).
- Subidos y verificados (`files get`, md5 + tamaño idénticos al local): **42** (ver tabla §1.1 para los ids).
- Hijos L7: 354 antes → 396 después del lote de contenido (42 antes de generar este manifiesto + los meta-archivos §1.2, que se suben tras generarlo y suman aparte).
- Verificación independiente posterior (re-listado completo + re-cómputo de md5 locales): **42/42 md5 OK, 0 faltantes, 0 diferencias** (bruto `persistencia_fase8_drive_despues_2026-12-10.json`).
- Tarjetas pedidas: **0** (precedente fases 3–7: la subida por GWS CLI no pidió tarjetas; esta tanda 42 con 0).
- **Nombres preexistentes en L7: 0.** Ningún archivo del lote existía ya en L7 por nombre; todos se subieron con su nombre propio, sin sufijos ni redundancias.

## 3. GitHub

- Destino: `Jaime393/MIU`, rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase8/`.
- Vía: `create_or_update_file`, 1 commit por archivo: **42** subidos por el driver (ver tabla §1.1 para los commits). Verificación independiente posterior por blob: **42/42 OK** (bruto `persistencia_fase8_github_verif_2026-12-10.json`).
- Ningún archivo del lote supera ~120 KB (el mayor es de 38.484 B) ni está vacío (0 B: ninguno): todos van por `create_or_update_file`; nada por `push-files`. Nada bajo `.github/workflows/` (403 conocido de la App).
- Estados del driver: {'OK': 42}. Sin duplicados: cada corrida verificó el blob remoto antes de cada subida y antes de cada reintento.
- Tarjetas: cada `call-tool` pide confirmación (precedente fase 7). Log: `persistencia_fase8_github_log_2026-12-10.jsonl`.

## 4. Punteros en Coord

- relay_config total: **1210** antes de la persistencia (dry-run); **1259** tras aplicar.
- Publicados: **11** nuevos en una corrida (bruto `persistencia_fase8_coord_aplicar_2026-12-10.json`, 2026-12-10T19:26:27Z). Todas las filas con read-back OK. Varias respuestas POST se perdieron por `RemoteDisconnected` (red inestable); cada una se confirmó por read-back sin reintentar a ciegas (0 duplicados).
- Todas las claves `barrido_fase8_*` estaban ausentes antes (0 filas, verificado en dry-run); ningún sufijo `_cierre_20261210` fue necesario.
- Verificación independiente final: **11/11 OK** (sha256 de cada valor idéntico al payload; bruto `persistencia_fase8_coord_verif_2026-12-10.json`; relay total en esa verificación: 1259).
- DISCREPANCIA OBSERVADA (no de este lote): el total de `relay_config` era **1.358** al cierre de fase 7 (2026-12-10 16:02Z) y **1.210** antes de esta tanda (medido dos veces, dos formas de consulta). Los punteros `barrido_fase7_*` siguen intactos (10/10 con su `updated_at` original; `barrido_fase7_*` = 12 filas, `barrido_*` = 64 filas). 148 filas desaparecieron de otras zonas de la tabla entre las 16:02Z y las ~19:25Z; causa NO SÉ. Además, durante la ventana de aplicación de esta tanda el total subió de 1.210 a 1.259 (+49 = 11 propios + 38 de otro escritor concurrente). Se registra, no se investiga aquí.
- ACTUALIZACIÓN 20:32Z (tras el cierre): re-verificación independiente de los 11 punteros: **11/11 OK** (bruto `persistencia_fase8_coord_verif_2026-12-10.json` reescrito, 2026-12-10T20:32:11Z), pero el total de `relay_config` cayó a **1.031** (−228 desde 1.259 en <1 h). Los 11 punteros de fase 8 sobreviven; la pérdida es de otras zonas de la tabla. Trayectoria del día: 1.358 (16:02Z) → 1.210 (~19:25Z) → 1.259 (~19:40Z) → 1.031 (20:32Z). Causa NO SÉ; se deja constancia para el coordinador.

| Clave | len | sha256[:12] | Read-back | updated_at (UTC) |
|---|---|---|---|---|
| `barrido_fase8_job12_2026-12-10` | 303 | `a80cd05df1a8` | OK | 2026-12-10T19:24:58.520711+00:00 |
| `barrido_fase8_job10_2026-12-10` | 264 | `4e5610ae0edc` | OK | 2026-12-10T19:25:00.263799+00:00 |
| `barrido_fase8_sonda_canada_2026-12-10` | 297 | `35352b32c04b` | OK | 2026-12-10T19:25:07.022618+00:00 |
| `barrido_fase8_rediag_canada_2026-12-10` | 280 | `8f1a26061d94` | OK | 2026-12-10T19:25:14.125255+00:00 |
| `barrido_fase8_ciclo_llm_2026-12-10` | 313 | `0890c95259e4` | OK | 2026-12-10T19:25:21.313599+00:00 |
| `barrido_fase8_vigilancia_2026-12-10` | 217 | `1fd78e67607d` | OK | 2026-12-10T19:25:29.413368+00:00 |
| `barrido_fase8_prep_a12_2026-12-10` | 218 | `d13c94712361` | OK | 2026-12-10T19:25:37.131133+00:00 |
| `barrido_fase8_prep_jobs_2026-12-10` | 221 | `51f510655e4e` | OK | 2026-12-10T19:25:44.068563+00:00 |
| `barrido_fase8_relay_2026-12-10` | 226 | `b4875e9ad185` | OK | 2026-12-10T19:26:02.433582+00:00 |
| `barrido_fase8_verif_jobs_2026-12-10` | 220 | `6edcd4b23ebe` | OK | 2026-12-10T19:26:14.750402+00:00 |
| `barrido_fase8_2026-12-10` | 484 | `3999da681bf4` | OK | 2026-12-10T19:26:21.752223+00:00 |

## 5. Higiene y exclusiones

- Higiene verificada sobre los 42 archivos del lote + los meta-archivos (medición 2026-12-10T20:07:43Z, 64 archivos escaneados, bruto `persistencia_fase8_higiene_2026-12-10.json`): **0 fragmentos `eyJ[…]`** (ni `eyJ`+10 ni `eyJ`+20), **0 tokens de bot de Telegram**, **0 valores** `sbp-/sk-/ghp-/gsk-/AIza/xoxb/AKIA/Bearer-largo`. Ningún archivo bloqueado por higiene; nada que sanitizar en esta tanda.
- Los flags de redacción citados en el código son solo texto del sanitizador, no valores: `5` ocurrencias de `[JWT-REDACTADO]` y `4` de `[TELEGRAM-BOT-TOKEN-REDACTED]` (en `re_diagnostico_canada_sonda.py`, `verif_jobs264_231_2026-12-11.py` y `re_diagnostico_canada_viva_2026-12-10.md`: las cadenas de reemplazo del `re.sub` de higiene de esos scripts; más 1+1 citas en este manifiesto y 1+1 en `persistencia_fase8_manifiesto_generar.py`).
- Las coincidencias del escaneo son solo nombres de clave (`supa_sbp_jaimepviccente`, `supa_sbp_dereckcito`, `sbp_vivos_v1`) y texto de higiene; ningún valor de clave/token/JWT se reproduce en este manifiesto ni en ningún bruto de esta tanda.
- `lista_decisiones_fase8.md` queda excluida (la publica el coordinador).

## 6. Pendientes (fuera de este lote, no se inventa aquí)

- `lista_decisiones_fase8.md` (aún no existe) e `informe_ejecucion_fase8_2026-12-10.md` (aún no existe): los publica el coordinador al final, con sus punteros si procede.
- La discrepancia de `relay_config` (§4) queda registrada; su causa es NO SÉ y no se investiga en este frente. Trayectoria completa del día: 1.358 (16:02Z) → 1.210 (~19:25Z) → 1.259 (~19:40Z) → 1.031 (20:32Z) → 1.108 (20:52Z, tras publicar el puntero 12).

## 7. Archivo tardío: `verificacion_consistencia_fase8.md`

- Apareció a las **19:31:47Z**, tras el cierre del lote de 42 (inventario 19:22Z). Higiene: escaneado en el pase de las 20:07:43Z con **0 valores** (bruto `persistencia_fase8_higiene_2026-12-10.json`); md5 estable en dos mediciones separadas 60 s.
- Medidas: **46.039 B**, md5 `992014930cc244f1aadb160af613a449`, blob `1c45ecda939c1cf90d3bbb467e006679a6a12dbf`.
- Drive L7: id `1qtNcd3H0U4W9k7IIe8sAYkdFIhrGoYHA`, md5 verificado por `files get`. Hijos L7 tras esta subida: **418** (417 + 1; el listado `persistencia_fase8_drive_final_2026-12-10.json` es anterior a esta subida y registra 417).
- GitHub: commit `930db9edeb7aabd7bd9e0f7c43a90a8dbd91ba08` (2026-12-10T20:50:07Z), blob remoto verificado `1c45ecda939c1cf90d3bbb467e006679a6a12dbf`.
- Coord: puntero 12 `barrido_fase8_consistencia_2026-12-10` (len 310, sha256[:12] `d23e1935cb67`, `updated_at` 2026-12-10T20:51:28.825982+00:00), publicado con read-back OK y re-verificado **12/12 OK** (bruto `persistencia_fase8_coord_verif_2026-12-10.json`, 2026-12-10T20:52:02Z, total 1.108).
- Nota de coherencia: las copias subidas de `persistencia_fase8_coord_payloads.json` y `persistencia_fase8_coord_verif_2026-12-10.json` llevan 11 filas/punteros (estado al cierre del lote); la fila 12 vive en los locales y en este manifiesto. Las copias subidas de `persistencia_fase8_coord_aplicar_2026-12-10.json` llevan la corrida de 11; la corrida del puntero 12 vive en el local (reescrito) y aquí.

---
*Manifiesto de persistencia de fase 8 — 2026-12-10. Solo SÉ con fuente y fecha. ρ(x) > 0. Zvvvvv.*
