# Rapport de structure v2 – Hi!ckathon #7

train   x_train_final.csv      shape=(869896, 218) mem=2057 Mo
test    x_test_final.csv       shape=(372812, 218) mem=886 Mo
italia  x_Italia.csv           shape=(438394, 216) mem=979 Mo
sample  sample_x_test.csv      shape=(10000, 218) mem=24 Mo
y_zero  y_test_zero.csv        shape=(372812, 3) mem=9 Mo

## Colonnes par famille et par fichier
- train: 218 col | méta=['id', 'clean_text', 'date', 'source'] | familles={'B_nrc_vad': 32, 'D_glove': 50, 'E_word_tfidf': 0, 'F_native': 37, 'G_en_lexicon': 38, 'H_ctx_vad': 28, 'I_char_tfidf': 0} | autres (29): ['log_n_characters', 'log_n_tokens', 'log_n_words', 'log_n_sentences', 'mean_word_length', 'std_word_length', 'median_word_length', 'max_word_length', 'mean_words_per_sentence', 'std_words_per_sentence', 'type_token_ratio', 'hapax_type_fraction', 'uppercase_word_fraction', 'numeric_token_fraction', 'question_density', 'exclamation_density', 'ellipsis_density', 'period_density', 'comma_density', 'semicolon_density', 'colon_density', 'dash_density', 'quotation_density', 'parenthesis_density', 'repeated_punctuation_density', 'question_present', 'exclamation_present', 'interruption_cue_present', 'negation_word_fraction']
- test: 218 col | méta=['id', 'clean_text', 'date', 'source'] | familles={'B_nrc_vad': 32, 'D_glove': 50, 'E_word_tfidf': 0, 'F_native': 37, 'G_en_lexicon': 38, 'H_ctx_vad': 28, 'I_char_tfidf': 0} | autres (29): ['log_n_characters', 'log_n_tokens', 'log_n_words', 'log_n_sentences', 'mean_word_length', 'std_word_length', 'median_word_length', 'max_word_length', 'mean_words_per_sentence', 'std_words_per_sentence', 'type_token_ratio', 'hapax_type_fraction', 'uppercase_word_fraction', 'numeric_token_fraction', 'question_density', 'exclamation_density', 'ellipsis_density', 'period_density', 'comma_density', 'semicolon_density', 'colon_density', 'dash_density', 'quotation_density', 'parenthesis_density', 'repeated_punctuation_density', 'question_present', 'exclamation_present', 'interruption_cue_present', 'negation_word_fraction']
- italia: 216 col | méta=['clean_text', 'date'] | familles={'B_nrc_vad': 32, 'D_glove': 50, 'E_word_tfidf': 0, 'F_native': 37, 'G_en_lexicon': 38, 'H_ctx_vad': 28, 'I_char_tfidf': 0} | autres (29): ['log_n_characters', 'log_n_tokens', 'log_n_words', 'log_n_sentences', 'mean_word_length', 'std_word_length', 'median_word_length', 'max_word_length', 'mean_words_per_sentence', 'std_words_per_sentence', 'type_token_ratio', 'hapax_type_fraction', 'uppercase_word_fraction', 'numeric_token_fraction', 'question_density', 'exclamation_density', 'ellipsis_density', 'period_density', 'comma_density', 'semicolon_density', 'colon_density', 'dash_density', 'quotation_density', 'parenthesis_density', 'repeated_punctuation_density', 'question_present', 'exclamation_present', 'interruption_cue_present', 'negation_word_fraction']
- sample: 218 col | méta=['id', 'clean_text', 'date', 'source'] | familles={'B_nrc_vad': 32, 'D_glove': 50, 'E_word_tfidf': 0, 'F_native': 37, 'G_en_lexicon': 38, 'H_ctx_vad': 28, 'I_char_tfidf': 0} | autres (29): ['log_n_characters', 'log_n_tokens', 'log_n_words', 'log_n_sentences', 'mean_word_length', 'std_word_length', 'median_word_length', 'max_word_length', 'mean_words_per_sentence', 'std_words_per_sentence', 'type_token_ratio', 'hapax_type_fraction', 'uppercase_word_fraction', 'numeric_token_fraction', 'question_density', 'exclamation_density', 'ellipsis_density', 'period_density', 'comma_density', 'semicolon_density', 'colon_density', 'dash_density', 'quotation_density', 'parenthesis_density', 'repeated_punctuation_density', 'question_present', 'exclamation_present', 'interruption_cue_present', 'negation_word_fraction']
  test: seulement dans train=[] | seulement dans test=[]
  italia: seulement dans train=['id', 'source'] | seulement dans italia=[]
  sample: seulement dans train=[] | seulement dans sample=[]

Cibles présentes dans le train ? {'valence_chunks_weighted_mean': False, 'arousal_chunks_weighted_mean': False}
Colonnes ressemblant à une cible dans le train : ['ctx_negative_high_arousal_fraction', 'ctx_positive_high_arousal_fraction', 'ctx_high_arousal_fraction', 'ctx_valence_std_high_arousal', 'ctx_arousal_mean_negative', 'ctx_arousal_mean_positive', 'ctx_valence_abs_neutral_q90', 'ctx_arousal_abs_neutral_q90', 'ctx_valence_abs_adjacent_change', 'ctx_arousal_abs_adjacent_change', 'ctx_negation_scope_valence_mean', 'ctx_negation_scope_arousal_mean', 'ctx_before_exclamation_arousal_mean', 'ctx_after_question_valence_mean', 'ctx_mixed_valence_local_fraction']

## Profil complet colonne par colonne (train, 218 colonnes)
Colonnes constantes (1 seule valeur) : []
Colonnes binaires : ['question_present', 'exclamation_present', 'interruption_cue_present', 'native_applause_cue', 'native_laughter_cue', 'native_interruption_cue', 'native_end_question', 'native_end_exclamation']
                                   col  fam   dtype  na%  n_unique                                                                                            note  zero%       mean      std     min       p1       p50      p99     max
                                    id meta   int64  0.0    869896                                                                           valeurs non affichées                                                                       
                            clean_text meta  object  0.0    701325                                                                    texte : mots p50=34, p99=350                                                                       
                                  date meta  object  0.0      7959                                                                           valeurs non affichées                                                                       
                                source meta  object  0.0         4 modalités : {'assemblee': 217474, 'senat': 217474, 'uk_commons': 217474, 'us_congress': 217474}                                                                       
                      log_n_characters    A float64  0.0      2503                                                                                                    0.0      5.227    1.413   1.099    2.303     5.318    7.645   7.911
                          log_n_tokens    A float64  0.0       492                                                                                                    0.0      3.747    1.276  0.6931    1.099     3.761    6.016    6.77
                           log_n_words    A float64  0.0       430                                                                                                    0.0      3.536    1.325       0   0.6931     3.584    5.869   6.084
                       log_n_sentences    A float64  0.0        58                                                                                                    0.0      1.496    0.693  0.6931   0.6931     1.386    3.178   4.466
                      mean_word_length    A float64  0.0     50418                                                                                                    0.0      4.568   0.7836       0      2.8     4.559      7.5      20
                       std_word_length    A float64  0.0    340848                                                                                                    1.9       2.67   0.6659       0        0      2.74    3.897     8.5
                    median_word_length    A float64  0.0        32                                                                                                    0.0      3.905   0.9235       0        2         4        8      20
                       max_word_length    A   int64  0.0        27                                                                                                    0.0      11.21    2.763       0        4        11       17      29
               mean_words_per_sentence    A float64  0.0      5595                                                                                                    0.0      13.53    9.764       0        1     11.94       44     217
                std_words_per_sentence    A float64  0.0     99519                                                                                                   28.1      6.478    6.553       0        0     5.381    25.94     163
                      type_token_ratio    A float64  0.0     12959                                                                                                    0.0      0.816   0.1636       0   0.4737    0.8333        1       1
                   hapax_type_fraction    A float64  0.0      4834                                                                                                    0.0     0.8556   0.1229       0   0.5882    0.8571        1       1
               uppercase_word_fraction    A float64  0.0      2798                                                                                                   64.6    0.01375  0.03329       0        0         0   0.1429       1
                numeric_token_fraction    A float64  0.0      5694                                                                                                   64.1    0.01208  0.02575       0        0         0   0.1111  0.6667
                      question_density    A float64  0.0      1885                                                                                                   77.3      1.182    3.465       0        0         0     12.5      50
                   exclamation_density    A float64  0.0      1320                                                                                                   88.1      1.767    6.893       0        0         0       50      50
                      ellipsis_density    A float64  0.0       857                                                                                                   96.3     0.1169    1.137       0        0         0    3.333     100
                        period_density    A float64  0.0      6195                                                                                                   16.6      7.308    7.788       0        0     4.918    33.33   71.43
                         comma_density    A float64  0.0      7133                                                                                                   30.6      3.616    3.334       0        0     3.571    14.29      50
                     semicolon_density    A float64  0.0      1899                                                                                                   93.9     0.0686   0.4022       0        0         0    1.781   35.33
                         colon_density    A float64  0.0      2061                                                                                                   89.1     0.1487    0.668       0        0         0     3.04      25
                          dash_density    A float64  0.0      3568                                                                                                   69.1     0.7479    1.932       0        0         0    9.091   82.15
                     quotation_density    A float64  0.0      6943                                                                                                   49.7      2.936    4.299       0        0    0.2692    16.67   52.24
                   parenthesis_density    A float64  0.0      1859                                                                                                   90.5     0.4262    2.102       0        0         0    8.696      50
          repeated_punctuation_density    A float64  0.0       707                                                                                                   98.9    0.03491   0.5559       0        0         0   0.4255     100
                      question_present    A   int64  0.0         2                                                                                                   77.3     0.2268   0.4188       0        0         0        1       1
                   exclamation_present    A   int64  0.0         2                                                                                                   88.1     0.1191   0.3239       0        0         0        1       1
              interruption_cue_present    A   int64  0.0         2                                                                                                   99.6   0.004028  0.06334       0        0         0        0       1
                negation_word_fraction    A float64  0.0      2799                                                                                                   61.7    0.01373  0.04855       0        0         0   0.1667       1
                     nrc_hit_count_log    B float64  0.0       350                                                                                                    0.8      3.105    1.395       0   0.6931     3.178    5.553   6.159
                     nrc_word_coverage    B float64  0.0     13417                                                                                                    0.8     0.6642   0.1561       0   0.1429     0.697        1       1
                            nrc_V_mean    B float64  0.0    368716                                                                                                    0.0     0.5599  0.06389       0    0.396      0.56   0.7553       1
                             nrc_V_std    B float64  0.0    578629                                                                                                    5.6     0.1239  0.05101       0        0    0.1361   0.2258   0.479
                             nrc_V_min    B float64  0.0       917                                                                                                    0.8     0.2971   0.1776       0   0.0095     0.296    0.722       1
                             nrc_V_max    B float64  0.0       800                                                                                                    0.0      0.819   0.1533       0     0.43     0.857        1       1
                          nrc_V_median    B float64  0.0      2822                                                                                                    0.0      0.528  0.06608       0   0.3955       0.5   0.7705       1
                             nrc_V_q10    B float64  0.0     12854                                                                                                    0.0     0.4445  0.08669       0   0.1791    0.4524    0.724       1
                             nrc_V_q90    B float64  0.0     12522                                                                                                    0.0     0.7188   0.1073       0     0.43     0.746   0.9075       1
              nrc_V_fraction_below_040    B float64  0.0      6129                                                                                                   38.0    0.07319    0.105       0        0   0.05161      0.5       1
              nrc_V_fraction_above_060    B float64  0.0      9347                                                                                                   14.4     0.3165   0.1925       0        0    0.3279        1       1
                nrc_V_mean_abs_neutral    B float64  0.0    371519                                                                                                    1.4     0.1059  0.04782       0        0    0.1052    0.282     0.5
                            nrc_A_mean    B float64  0.0    378331                                                                                                    0.0      0.461   0.0565       0     0.23     0.468   0.5902       1
                             nrc_A_std    B float64  0.0    583942                                                                                                    5.5     0.1055  0.04527       0        0    0.1173   0.1923   0.448
                             nrc_A_min    B float64  0.0       794                                                                                                    4.2     0.2396   0.1252       0        0      0.23    0.523       1
                             nrc_A_max    B float64  0.0       873                                                                                                    0.0     0.7132   0.1755       0     0.23     0.729        1       1
                          nrc_A_median    B float64  0.0      2497                                                                                                    0.0     0.4743  0.05875       0     0.23       0.5   0.5785       1
                             nrc_A_q10    B float64  0.0     11265                                                                                                    0.0       0.34  0.07523       0   0.1866    0.3304   0.5333       1
                             nrc_A_q90    B float64  0.0     13305                                                                                                    0.0     0.5718  0.09351       0     0.23    0.5673   0.7872       1
              nrc_A_fraction_below_040    B float64  0.0      8127                                                                                                   12.9     0.2755   0.1964       0        0    0.2552        1       1
              nrc_A_fraction_above_060    B float64  0.0      6411                                                                                                   29.3    0.09496   0.1039       0        0   0.08571      0.5       1
                nrc_A_mean_abs_neutral    B float64  0.0    351749                                                                                                    1.3    0.09123  0.04394       0        0    0.0887     0.27     0.5
                            nrc_D_mean    B float64  0.0    365067                                                                                                    0.0     0.5488  0.07129       0     0.25     0.553   0.7225       1
                             nrc_D_std    B float64  0.0    576534                                                                                                    5.6     0.1256  0.04664       0        0    0.1358   0.2278  0.3925
                             nrc_D_min    B float64  0.0       902                                                                                                    0.0     0.3122    0.134       0   0.0405     0.276    0.618       1
                             nrc_D_max    B float64  0.0       860                                                                                                    0.0     0.8197   0.1572       0     0.25     0.854        1       1
                          nrc_D_median    B float64  0.0      2822                                                                                                    0.0     0.5202  0.06856       0     0.25    0.5105    0.726       1
                             nrc_D_q10    B float64  0.0     11161                                                                                                    0.0     0.4207  0.08179       0     0.25     0.416   0.6462       1
                             nrc_D_q90    B float64  0.0     14058                                                                                                    0.0     0.7108   0.1124       0     0.25    0.7327   0.8872       1
              nrc_D_fraction_below_040    B float64  0.0      6001                                                                                                   27.5     0.1271    0.181       0        0   0.09091        1       1
              nrc_D_fraction_above_060    B float64  0.0      9162                                                                                                    8.6     0.3089    0.166       0        0       0.3        1       1
                nrc_D_mean_abs_neutral    B float64  0.0    367633                                                                                                    1.3     0.1104  0.04616       0        0    0.1038    0.259     0.5
                         glove_mean_00    D float64  0.0    659478                                                                                                    0.0     0.2548   0.1534  -1.821  -0.1979    0.2722   0.5772   2.086
                         glove_mean_01    D float64  0.0    667064                                                                                                    0.0     0.1294   0.1452   -2.25  -0.2616    0.1178   0.5123   1.849
                         glove_mean_02    D float64  0.0    669612                                                                                                    0.0   -0.05709   0.1625  -2.309  -0.5461  -0.05885   0.3642    2.04
                         glove_mean_03    D float64  0.0    666694                                                                                                    0.0   -0.08842   0.1406  -2.176  -0.4505  -0.09709   0.2685   2.089
                         glove_mean_04    D float64  0.0    655796                                                                                                    0.0      0.357   0.1531   -2.32 -0.03924     0.355   0.7271   1.978
                         glove_mean_05    D float64  0.0    665897                                                                                                    0.0     0.1353   0.1682  -2.452  -0.4178    0.1461   0.5391   2.423
                         glove_mean_06    D float64  0.0    658039                                                                                                    0.0    -0.2857   0.1668  -2.005  -0.6586   -0.3022   0.2126   2.466
                         glove_mean_07    D float64  0.0    668836                                                                                                    0.0    -0.0863   0.1574  -2.116  -0.4706  -0.09569   0.3468   1.773
                         glove_mean_08    D float64  0.0    667709                                                                                                    0.0    -0.1383   0.1601  -2.537   -0.578   -0.1354   0.2634   2.309
                         glove_mean_09    D float64  0.0    667544                                                                                                    0.0    -0.1341   0.1887  -2.596  -0.6085   -0.1334   0.5392   2.341
                         glove_mean_10    D float64  0.0    670568                                                                                                    0.0   -0.02859   0.1382  -1.816  -0.4325   -0.0154   0.2775   1.538
                         glove_mean_11    D float64  0.0    668554                                                                                                    0.0     0.1239   0.1852  -2.205  -0.2947    0.1053   0.7044   1.985
                         glove_mean_12    D float64  0.0    658184                                                                                                    0.0    -0.2931   0.1649  -1.733  -0.7526    -0.289   0.1095   1.966
                         glove_mean_13    D float64  0.0    663750                                                                                                    0.0    -0.1271   0.1357  -2.274   -0.462   -0.1327   0.3009   2.199
                         glove_mean_14    D float64  0.0    659487                                                                                                    0.0     0.3434   0.1756  -1.839  -0.1265    0.3379   0.8753   2.279
                         glove_mean_15    D float64  0.0    663170                                                                                                    0.0     0.1968   0.1455  -1.797  -0.1722    0.2078   0.5828   1.775
                         glove_mean_16    D float64  0.0    667734                                                                                                    0.0    0.08928   0.1479  -2.343  -0.2895    0.1002   0.4809   2.197
                         glove_mean_17    D float64  0.0    668442                                                                                                    0.0    -0.1291   0.1783  -1.946  -0.6215     -0.11   0.2413   2.036
                         glove_mean_18    D float64  0.0    666789                                                                                                    0.0    -0.1361   0.1735  -2.629  -0.6127   -0.1453   0.3627   1.755
                         glove_mean_19    D float64  0.0    658604                                                                                                    0.0    -0.3439   0.1568  -2.114  -0.7662   -0.3444  0.09736   2.417
                         glove_mean_20    D float64  0.0    669230                                                                                                    0.0    0.04984   0.1696  -2.395  -0.5298   0.05958   0.4197   2.553
                         glove_mean_21    D float64  0.0    668365                                                                                                    0.0     0.1088   0.1638  -1.984  -0.2371    0.1032   0.6506   1.964
                         glove_mean_22    D float64  0.0    665577                                                                                                    0.0      0.176   0.1629  -1.988  -0.2073    0.1695   0.6575   2.808
                         glove_mean_23    D float64  0.0    667643                                                                                                    0.0    -0.1031   0.1368  -2.289  -0.4211   -0.1033   0.3189    2.35
                         glove_mean_24    D float64  0.0    669105                                                                                                    0.0      0.128   0.1899  -1.832  -0.2683    0.1086   0.7434   2.109
                         glove_mean_25    D float64  0.0    623646                                                                                                    0.0     -1.558   0.2717  -2.941   -2.007    -1.584  -0.6487   1.704
                         glove_mean_26    D float64  0.0    659644                                                                                                    0.0    -0.3061   0.1956  -2.229  -0.9248   -0.2977   0.1459   2.031
                         glove_mean_27    D float64  0.0    670454                                                                                                    0.0   0.007033   0.1495   -1.83  -0.2904 -0.007417   0.4723   1.923
                         glove_mean_28    D float64  0.0    669750                                                                                                    0.0    0.03111   0.2545  -2.197  -0.5653   0.05225   0.7519    2.06
                         glove_mean_29    D float64  0.0    667847                                                                                                    0.0    -0.1226   0.2174  -1.967  -0.7764   -0.1188   0.3803   1.934
                         glove_mean_30    D float64  0.0    611884                                                                                                    0.0      3.004   0.4717  -1.958    1.438      3.16    3.645   4.366
                         glove_mean_31    D float64  0.0    667935                                                                                                    0.0    0.09211   0.2004  -1.984  -0.3701    0.1107   0.6167    1.91
                         glove_mean_32    D float64  0.0    659078                                                                                                    0.0    -0.3942   0.2004  -2.309  -0.9829   -0.3845   0.1537    1.82
                         glove_mean_33    D float64  0.0    658015                                                                                                    0.0    -0.3496    0.199  -2.472  -0.7834   -0.3752   0.2325    2.57
                         glove_mean_34    D float64  0.0    670654                                                                                                    0.0  -0.004842   0.1473  -2.468  -0.3932  0.006262   0.3863    1.65
                         glove_mean_35    D float64  0.0    666838                                                                                                    0.0    -0.1962   0.1835  -2.136   -0.767   -0.1638   0.2024   1.891
                         glove_mean_36    D float64  0.0    668186                                                                                                    0.0     0.1468   0.1655  -1.903  -0.1893    0.1158   0.6288    2.01
                         glove_mean_37    D float64  0.0    667476                                                                                                    0.0    0.08403   0.1446  -2.966  -0.3212   0.09108   0.4522   1.756
                         glove_mean_38    D float64  0.0    670677                                                                                                    0.0    0.01157   0.1564  -2.686  -0.4554  0.006489   0.4027   2.015
                         glove_mean_39    D float64  0.0    665706                                                                                                    0.0     -0.145   0.1377  -1.921   -0.549   -0.1404   0.1922   1.978
                         glove_mean_40    D float64  0.0    661894                                                                                                    0.0    -0.1672   0.1492  -1.697  -0.4859   -0.1925   0.3198   2.039
                         glove_mean_41    D float64  0.0    669650                                                                                                    0.0    0.07627   0.1369  -1.869  -0.2504    0.0622   0.4827    2.08
                         glove_mean_42    D float64  0.0    670384                                                                                                    0.0   -0.02801   0.1667  -2.148  -0.4745  -0.00942   0.3818   2.289
                         glove_mean_43    D float64  0.0    667191                                                                                                    0.0     0.1175   0.1725  -2.069  -0.3817    0.1306   0.5517    1.93
                         glove_mean_44    D float64  0.0    667068                                                                                                    0.0    -0.1517    0.158  -2.323  -0.5564   -0.1434   0.2442   1.763
                         glove_mean_45    D float64  0.0    667501                                                                                                    0.0    0.08791   0.1138  -2.206  -0.2506   0.08769    0.367   2.068
                         glove_mean_46    D float64  0.0    659753                                                                                                    0.0      -0.26    0.149  -2.188  -0.6374   -0.2618   0.1865   2.286
                         glove_mean_47    D float64  0.0    669564                                                                                                    0.0    0.03927   0.2227  -2.106  -0.6639   0.06082   0.7037     2.1
                         glove_mean_48    D float64  0.0    670586                                                                                                    0.0    0.02639   0.1481  -1.602  -0.2432  0.001269   0.5716   2.181
                         glove_mean_49    D float64  0.0    670473                                                                                                    0.0    0.05454   0.2114  -1.906  -0.3861   0.02604   0.7951    2.02
         native_first_singular_density    F float64  0.0      3959                                                                                                   44.9    0.02689  0.04347       0        0  0.009804      0.2       1
           native_first_plural_density    F float64  0.0      3872                                                                                                   67.4   0.009796   0.0238       0        0         0      0.1       1
          native_second_person_density    F float64  0.0      2545                                                                                                   87.3    0.00538  0.02593       0        0         0   0.1364       1
           native_third_person_density    F float64  0.0      3897                                                                                                   55.9    0.01555  0.03313       0        0         0   0.1667       1
              native_negations_density    F float64  0.0      3247                                                                                                   62.1    0.01605    0.054       0        0         0   0.2222       1
             native_obligation_density    F float64  0.0      1547                                                                                                   86.8   0.001922 0.008504       0        0         0  0.03158     0.5
            native_possibility_density    F float64  0.0      1713                                                                                                   80.1   0.003331  0.01154       0        0         0  0.04545       1
            native_uncertainty_density    F float64  0.0       820                                                                                                   96.0   0.000542 0.006999       0        0         0  0.01389       1
              native_certainty_density    F float64  0.0       940                                                                                                   93.7   0.001052  0.01678       0        0         0  0.01754       1
               native_contrast_density    F float64  0.0      1841                                                                                                   75.0   0.004277  0.01535       0        0         0  0.04545       1
                  native_cause_density    F float64  0.0      1510                                                                                                   81.8   0.003026  0.01218       0        0         0  0.04167       1
            native_conditional_density    F float64  0.0      1632                                                                                                   80.7   0.003575   0.0226       0        0         0  0.04545       1
         native_positive_frame_density    F float64  0.0      1270                                                                                                   92.0  0.0009921 0.005769       0        0         0  0.02083     0.5
         native_negative_frame_density    F float64  0.0      1126                                                                                                   95.1  0.0006298 0.005901       0        0         0  0.01515       1
                native_address_density    F float64  0.0      3229                                                                                                   63.0    0.02949  0.06575       0        0         0   0.2857       1
                   native_applause_cue    F   int64  0.0         2                                                                                                   99.7   0.002514  0.05008       0        0         0        0       1
                   native_laughter_cue    F   int64  0.0         2                                                                                                  100.0  0.0004242  0.02059       0        0         0        0       1
               native_interruption_cue    F   int64  0.0         2                                                                                                   99.9  0.0005208  0.02281       0        0         0        0       1
        native_bracketed_stage_density    F float64  0.0      1560                                                                                                   90.7   0.003069  0.01627       0        0         0  0.07143       1
         native_square_bracket_density    F float64  0.0      2359                                                                                                   99.1  8.961e-05 0.001241       0        0         0        0 0.09236
       native_quote_character_fraction    F float64  0.0      6880                                                                                                   94.3  0.0003699 0.003262       0        0         0 0.007905  0.3333
            native_punctuation_entropy    F float64  0.0     67361                                                                                                   14.8     0.7502   0.3259      -0       -0     0.865        1       1
     native_question_sentence_fraction    F float64  0.0       206                                                                                                   77.3      0.124   0.2824       0        0         0        1       1
  native_exclamation_sentence_fraction    F float64  0.0       120                                                                                                   88.1    0.09143   0.2763       0        0         0        1       1
          native_question_last_quarter    F float64  0.0        46                                                                                                   81.4     0.1685   0.3632       0        0         0        1       1
       native_exclamation_last_quarter    F float64  0.0        30                                                                                                   89.9    0.09561   0.2898       0        0         0        1       1
    native_nonascii_character_fraction    F float64  0.0     30860                                                                                                   59.1    0.01401  0.02126       0        0         0  0.08696  0.6774
       native_digit_character_fraction    F float64  0.0     35677                                                                                                   64.1   0.006836   0.0173       0        0         0  0.08108     0.8
             native_long_word_fraction    F float64  0.0      8676                                                                                                   22.2    0.08739  0.09371       0        0   0.07452      0.4       1
        native_titlecase_word_fraction    F float64  0.0     15111                                                                                                    2.4     0.2048   0.1732       0        0    0.1549        1       1
         native_word_bigram_repetition    F float64  0.0     10909                                                                                                   54.9    0.03017  0.04708       0        0         0   0.1869  0.8919
           native_sentence_length_skew    F float64  0.0    265071                                                                                                   42.0     0.3199   0.5531  -2.213  -0.7351         0    1.854   6.422
      native_char_punctuation_fraction    F float64  0.0     45434                                                                                                    0.0     0.0433  0.02893       0  0.00974   0.03493   0.1579       1
                   native_end_question    F   int64  0.0         2                                                                                                   83.2     0.1684   0.3742       0        0         0        1       1
                native_end_exclamation    F   int64  0.0         2                                                                                                   90.6    0.09446   0.2925       0        0         0        1       1
         native_question_first_quarter    F float64  0.0        36                                                                                                   98.4    0.01062   0.0927       0        0         0      0.5       1
      native_exclamation_first_quarter    F float64  0.0        29                                                                                                   98.9   0.007805  0.08074       0        0         0   0.3333       1
                  en_pronoun_i_density    G float64  0.0      4033                                                                                                   43.7    0.02816  0.04386       0        0   0.01124      0.2       1
                 en_pronoun_we_density    G float64  0.0      3927                                                                                                   66.9    0.01052  0.02588       0        0         0   0.1111       1
                en_pronoun_you_density    G float64  0.0      2624                                                                                                   86.9   0.006007  0.02962       0        0         0   0.1429       1
               en_pronoun_they_density    G float64  0.0      3004                                                                                                   77.9   0.004633  0.01584       0        0         0  0.05505     0.5
                 en_possessive_density    G float64  0.0      3491                                                                                                   59.1    0.01195  0.02339       0        0         0      0.1       1
                   en_negation_density    G float64  0.0      2660                                                                                                   59.1    0.01704  0.05431       0        0         0      0.2       1
                    en_hedging_density    G float64  0.0      1459                                                                                                   85.6   0.002376  0.01131       0        0         0  0.03846       1
                  en_certainty_density    G float64  0.0       946                                                                                                   92.8   0.002996  0.04452       0        0         0  0.02273       1
                 en_obligation_density    G float64  0.0      1897                                                                                                   79.1   0.003753  0.01279       0        0         0  0.05455     0.5
                 en_permission_density    G float64  0.0      1511                                                                                                   81.0   0.003105  0.01115       0        0         0  0.04348       1
                     en_future_density    G float64  0.0      2520                                                                                                   68.6    0.00898  0.02366       0        0         0    0.125       1
                       en_past_density    G float64  0.0      2699                                                                                                   76.3   0.006515  0.02319       0        0         0      0.1       1
                en_conditional_density    G float64  0.0      1466                                                                                                   83.5   0.002648 0.009871       0        0         0  0.04167       1
                   en_contrast_density    G float64  0.0      1481                                                                                                   77.8   0.003519  0.01363       0        0         0     0.04       1
                     en_causal_density    G float64  0.0      1358                                                                                                   83.5   0.002406  0.01022       0        0         0  0.03448       1
                en_consequence_density    G float64  0.0      1038                                                                                                   91.3    0.00122 0.007073       0        0         0  0.02469     0.5
                   en_additive_density    G float64  0.0      3980                                                                                                   48.6    0.01861  0.02791       0        0  0.008772   0.1053       1
             en_positive_frame_density    G float64  0.0      1449                                                                                                   87.0   0.001876   0.0101       0        0         0   0.0303       1
             en_negative_frame_density    G float64  0.0      1128                                                                                                   94.5  0.0007435 0.007223       0        0         0  0.01639       1
                     en_thanks_density    G float64  0.0      1166                                                                                                   91.1   0.002113  0.01796       0        0         0  0.03448       1
              en_confrontation_density    G float64  0.0       785                                                                                                   98.2  0.0002228 0.003569       0        0         0 0.006024       1
                en_cooperation_density    G float64  0.0      1338                                                                                                   87.6   0.002874  0.01511       0        0         0  0.09091     0.5
                   en_evidence_density    G float64  0.0      1579                                                                                                   90.9   0.001314 0.007865       0        0         0  0.02632       1
                 en_comparison_density    G float64  0.0      2143                                                                                                   84.5   0.003167  0.01609       0        0         0  0.04679       1
             en_polite_address_density    G float64  0.0      4751                                                                                                   55.7    0.03849    0.072       0        0         0      0.3       1
                   en_emphasis_density    G float64  0.0      1023                                                                                                   91.2   0.003507  0.04856       0        0         0  0.02439       1
                en_intensifier_density    G float64  0.0      1369                                                                                                   87.4   0.004018  0.04528       0        0         0  0.03636       1
                  en_downtoner_density    G float64  0.0       696                                                                                                   97.3   0.000316 0.004519       0        0         0 0.009901       1
               en_negation_first_third    G float64  0.0       524                                                                                                   81.1     0.0146  0.07378       0        0         0     0.25       1
                en_negation_last_third    G float64  0.0       601                                                                                                   78.3    0.02073  0.08143       0        0         0      0.5       1
                  en_hedge_first_third    G float64  0.0       335                                                                                                   94.4   0.002437  0.02063       0        0         0  0.05556       1
                   en_hedge_last_third    G float64  0.0       360                                                                                                   94.6   0.002001  0.01523       0        0         0     0.05       1
         en_question_sentence_fraction    G float64  0.0       206                                                                                                   77.7     0.1244   0.2845       0        0         0        1       1
      en_exclamation_sentence_fraction    G float64  0.0       117                                                                                                   88.6    0.09019   0.2755       0        0         0        1       1
              en_question_last_quarter    G float64  0.0        46                                                                                                   81.5     0.1677   0.3626       0        0         0        1       1
           en_exclamation_last_quarter    G float64  0.0        32                                                                                                   90.2    0.09444   0.2899       0        0         0        1       1
             en_word_bigram_repetition    G float64  0.0     11135                                                                                                   53.4    0.03334  0.05137       0        0         0   0.1967  0.9958
      en_negative_positive_frame_ratio    G float64  0.0        52                                                                                                    0.0     0.4849  0.07613 0.07143     0.25       0.5   0.6667    0.95
    ctx_negative_high_arousal_fraction    H float64  0.0      3695                                                                                                   60.4    0.01995  0.05647       0        0         0      0.2       1
    ctx_positive_high_arousal_fraction    H float64  0.0      5149                                                                                                   37.8    0.05452  0.07428       0        0   0.03871   0.3333       1
         ctx_extreme_negative_fraction    H float64  0.0      4608                                                                                                   49.8    0.03827  0.08127       0        0  0.005464   0.3333       1
         ctx_extreme_positive_fraction    H float64  0.0      8229                                                                                                   22.2     0.1704   0.1516       0        0    0.1667        1       1
             ctx_high_arousal_fraction    H float64  0.0      6411                                                                                                   29.3    0.09496   0.1039       0        0   0.08571      0.5       1
          ctx_valence_std_high_arousal    H float64  0.0    361266                                                                                                   45.9    0.09824   0.1076       0        0     0.052   0.3309  0.4905
             ctx_arousal_mean_negative    H float64  0.0     98767                                                                                                    0.1     0.5004  0.09865       0     0.26       0.5    0.819       1
             ctx_arousal_mean_positive    H float64  0.0    240325                                                                                                    0.0     0.4713  0.06502       0     0.29    0.4742     0.66       1
           ctx_valence_abs_neutral_q90    H float64  0.0     18653                                                                                                    1.4     0.2466  0.09421       0        0    0.2645    0.417     0.5
           ctx_arousal_abs_neutral_q90    H float64  0.0     18623                                                                                                    1.3     0.1971   0.0734       0        0      0.21   0.3408     0.5
  ctx_lexical_emotional_magnitude_mean    H float64  0.0    591395                                                                                                    1.1     0.1569  0.05588       0        0    0.1574   0.3393   0.669
       ctx_valence_abs_adjacent_change    H float64  0.0    353414                                                                                                    5.6     0.1406   0.0661       0        0    0.1452    0.365   0.958
       ctx_arousal_abs_adjacent_change    H float64  0.0    346033                                                                                                    5.5      0.118  0.05731       0        0    0.1239    0.276   0.896
                ctx_emotional_run_mean    H float64  0.0      2434                                                                                                   12.1      1.169   0.5276       0        0     1.261    2.333      10
                 ctx_emotional_run_max    H   int64  0.0        14                                                                                                   12.1      2.266    1.497       0        0         2        6      13
ctx_emotional_word_density_first_third    H float64  0.0      3070                                                                                                   27.1     0.2103   0.1928       0        0    0.2143        1       1
 ctx_emotional_word_density_last_third    H float64  0.0      2968                                                                                                   26.6     0.2098   0.1595       0        0    0.2353      0.6       1
          ctx_emotional_first_last_gap    H float64  0.0      3635                                                                                                   29.2 -0.0004912   0.2338      -1       -1         0      0.5       1
       ctx_negation_scope_hit_fraction    H float64  0.0      4906                                                                                                   62.8    0.03853  0.09124       0        0         0      0.5       1
  ctx_negation_scope_positive_fraction    H float64  0.0      2459                                                                                                   72.8    0.01185  0.04307       0        0         0     0.15       1
  ctx_negation_scope_negative_fraction    H float64  0.0      1459                                                                                                   83.7   0.004883  0.02683       0        0         0  0.08333       1
       ctx_negation_scope_valence_mean    H float64  0.0     49430                                                                                                    0.0     0.5174   0.0634       0   0.3493       0.5     0.74       1
       ctx_negation_scope_arousal_mean    H float64  0.0     48262                                                                                                    0.0     0.4833  0.05396       0    0.286       0.5   0.6107       1
    ctx_intensifier_scope_hit_fraction    H float64  0.0      2162                                                                                                   87.7   0.005473  0.02753       0        0         0  0.09524       1
  ctx_intensifier_scope_magnitude_mean    H float64  0.0     13243                                                                                                   88.1    0.02119  0.06616       0        0         0   0.3243     0.5
   ctx_before_exclamation_arousal_mean    H float64  0.0     13605                                                                                                    0.0      0.496  0.03263       0   0.3478       0.5   0.5772       1
       ctx_after_question_valence_mean    H float64  0.0     19579                                                                                                    0.0     0.5058  0.03262       0   0.4605       0.5   0.6684       1
      ctx_mixed_valence_local_fraction    H float64  0.0      2065                                                                                                   59.2    0.02814  0.06623       0        0         0     0.25       1

## Doublons de texte
- train: 701,325 textes uniques / 869,896 lignes | lignes en doublon : 21.5%
  par parlement : {'assemblee': 0.28, 'senat': 0.39, 'uk_commons': 0.044, 'us_congress': 0.145}
  longueur médiane des doublons : 7 mots (vs 57 pour les uniques)
- test: 307,663 textes uniques / 372,812 lignes | lignes en doublon : 19.6%
  par parlement : {'assemblee': 0.241, 'senat': 0.347, 'uk_commons': 0.058, 'us_congress': 0.139}
  longueur médiane des doublons : 7 mots (vs 57 pour les uniques)
- italia: 303,097 textes uniques / 438,394 lignes | lignes en doublon : 34.3%
  longueur médiane des doublons : 7 mots (vs 48 pour les uniques)
- textes du test déjà présents dans le train : 0.0%

## Template : (372812, 3), colonnes=['id', 'valence_chunks_weighted_mean', 'arousal_chunks_weighted_mean']
- train: id min=0 max=869895 | uniques=True | part des id dans le template=0.000
- test: id min=869896 max=1242707 | uniques=True | part des id dans le template=1.000
- sample: id min=31 max=869721 | uniques=True | part des id dans le template=0.000
  template ⊂ test ? 1.000

## Parlements
- train: {'assemblee': 217474, 'senat': 217474, 'uk_commons': 217474, 'us_congress': 217474}
- test: {'assemblee': 93203, 'senat': 93203, 'uk_commons': 93203, 'us_congress': 93203}
- sample: {'uk_commons': 2613, 'senat': 2498, 'us_congress': 2446, 'assemblee': 2443}

## Période par parlement (train)
dates non parsées : 0.000%
                min  median     max   count
source                                     
assemblee    2007.0  2016.0  2024.0  217471
senat        1996.0  2011.0  2026.0  217474
uk_commons   1988.0  2006.0  2019.0  217474
us_congress  1994.0  2005.0  2024.0  217474

Discours par année et parlement (train) :
source  assemblee  senat  uk_commons  us_congress
date                                             
1988.0          0      0         854            0
1989.0          0      0        7291            0
1990.0          0      0        7356            0
1991.0          0      0        6824            0
1992.0          0      0        5122            0
1993.0          0      0        6660            0
1994.0          0      0        5894         8699
1995.0          0      0        5814        16505
1996.0          0   3094        6007         9358
1997.0          0   4176        4670         9057
1998.0          0   4667        6711         9387
1999.0          0   6407        6131         9679
2000.0          0   6749        7017         8498
2001.0          0   5901        5719         8515
2002.0          0   5091        5976         6996
2003.0          0   8870        6733         9786
2004.0          0   8392        6558         7161
2005.0          0   8222        5646         8519
2006.0          0   8841        6448         6935
2007.0       4943   5280        6384        10556
2008.0       9976   7427        7030         6597
2009.0      13136  10863        6342         7839
2010.0      11260   9994        7853         6447
2011.0       9460   7796        9145         7076
2012.0       7274   4518        8047         5435
2013.0      17238   9742        8720         5818
2014.0      12520   6772        7844         4918
2015.0      12863   9798        7469         6015
2016.0      11011   7670        8630         4589
2017.0       8573   3758        7959         5283
2018.0      19351   8211        9971         4431
2019.0      13780   8272        8649         4484
2020.0      15258   6263           0         3453
2021.0      14829   8380           0         3953
2022.0      10011   5687           0         3592
2023.0      18408   8942           0         4127
2024.0       7580   5198           0         3766
2025.0          0   9314           0            0
2026.0          0   3179           0            0

Période par parlement (test) :
                min  median     max  count
source                                    
assemblee    2007.0  2016.0  2024.0  93200
senat        1996.0  2011.0  2026.0  93203
uk_commons   1988.0  2006.0  2019.0  93203
us_congress  1994.0  2005.0  2024.0  93203

## Longueur (mots, texte source) par parlement
                count  mean    std  min   10%   50%    90%    max
source                                                           
assemblee    217474.0  49.0   68.0  1.0   4.0  15.0  147.0  426.0
senat        217474.0  52.0   74.0  1.0   4.0  11.0  168.0  392.0
uk_commons   217474.0  88.0   77.0  1.0  14.0  69.0  187.0  428.0
us_congress  217474.0  97.0  107.0  3.0  10.0  38.0  277.0  439.0
Discours de moins de 5 mots : {'assemblee': 0.114, 'senat': 0.116, 'uk_commons': 0.023, 'us_congress': 0.011}

## Manquants : 0 colonnes avec NA -> {}
Part de nrc_V_mean == 0.5 (fallback « aucun mot NRC ») par parlement : {'assemblee': 0.022, 'senat': 0.027, 'uk_commons': 0.005, 'us_congress': 0.002}
GloVe tout à zéro (aucun mot connu) par parlement : {'assemblee': 0.001, 'senat': 0.0, 'uk_commons': 0.0, 'us_congress': 0.0}

## Moyennes des variables clés par parlement (train)
source                                assemblee   senat  uk_commons  us_congress
nrc_V_mean                               0.5497  0.5428      0.5697       0.5776
nrc_A_mean                               0.4540  0.4537      0.4668       0.4695
nrc_D_mean                               0.5323  0.5428      0.5510       0.5693
nrc_hit_count_log                        2.6074  2.5755      3.7870       3.4510
nrc_word_coverage                        0.6532  0.6432      0.7251       0.6355
ctx_extreme_negative_fraction            0.0440  0.0338      0.0423       0.0330
ctx_extreme_positive_fraction            0.1602  0.1245      0.1997       0.1972
ctx_high_arousal_fraction                0.0849  0.0694      0.1036       0.1219
ctx_lexical_emotional_magnitude_mean     0.1584  0.1398      0.1655       0.1639
exclamation_density                      3.5267  3.5019      0.0388       0.0009
question_density                         1.4046  1.7719      1.1056       0.4443
native_positive_frame_density            0.0002  0.0001      0.0027       0.0010
native_negative_frame_density            0.0007  0.0005      0.0009       0.0004
en_confrontation_density                 0.0003  0.0002      0.0002       0.0002
en_intensifier_density                   0.0049  0.0064      0.0031       0.0017
log_n_words                              3.0960  3.0580      4.1012       3.8900

Quantiles globaux :
                                         count    mean     std  min      1%     10%     50%     90%      99%      max
nrc_V_mean                            869896.0  0.5599  0.0639  0.0  0.3960  0.5000  0.5600  0.6207   0.7553   1.0000
nrc_A_mean                            869896.0  0.4610  0.0565  0.0  0.2300  0.4122  0.4680  0.5087   0.5902   1.0000
nrc_D_mean                            869896.0  0.5488  0.0713  0.0  0.2500  0.4954  0.5530  0.6126   0.7225   1.0000
nrc_hit_count_log                     869896.0  3.1052  1.3952  0.0  0.6931  1.3863  3.1781  4.9767   5.5530   6.1591
nrc_word_coverage                     869896.0  0.6642  0.1561  0.0  0.1429  0.4706  0.6970  0.8000   1.0000   1.0000
ctx_extreme_negative_fraction         869896.0  0.0383  0.0813  0.0  0.0000  0.0000  0.0055  0.0943   0.3333   1.0000
ctx_extreme_positive_fraction         869896.0  0.1704  0.1516  0.0  0.0000  0.0000  0.1667  0.3235   1.0000   1.0000
ctx_high_arousal_fraction             869896.0  0.0950  0.1039  0.0  0.0000  0.0000  0.0857  0.2000   0.5000   1.0000
ctx_lexical_emotional_magnitude_mean  869896.0  0.1569  0.0559  0.0  0.0000  0.0940  0.1574  0.2065   0.3393   0.6690
exclamation_density                   869896.0  1.7671  6.8932  0.0  0.0000  0.0000  0.0000  0.9901  50.0000  50.0000
question_density                      869896.0  1.1816  3.4649  0.0  0.0000  0.0000  0.0000  3.1746  12.5000  50.0000
native_positive_frame_density         869896.0  0.0010  0.0058  0.0  0.0000  0.0000  0.0000  0.0000   0.0208   0.5000
native_negative_frame_density         869896.0  0.0006  0.0059  0.0  0.0000  0.0000  0.0000  0.0000   0.0152   1.0000
en_confrontation_density              869896.0  0.0002  0.0036  0.0  0.0000  0.0000  0.0000  0.0000   0.0060   1.0000
en_intensifier_density                869896.0  0.0040  0.0453  0.0  0.0000  0.0000  0.0000  0.0051   0.0364   1.0000
log_n_words                           869896.0  3.5363  1.3253  0.0  0.6931  1.9459  3.5835  5.3375   5.8693   6.0845

## Corrélations Spearman entre variables clés
                                      nrc_V_mean  nrc_A_mean  nrc_D_mean  nrc_hit_count_log  nrc_word_coverage  ctx_extreme_negative_fraction  ctx_extreme_positive_fraction  ctx_high_arousal_fraction  ctx_lexical_emotional_magnitude_mean  exclamation_density  question_density  native_positive_frame_density  native_negative_frame_density  en_confrontation_density  en_intensifier_density  log_n_words
nrc_V_mean                                  1.00        0.04        0.46               0.15               0.08                          -0.30                           0.79                       0.16                                  0.34                 0.01             -0.10                           0.13                          -0.06                     -0.04                    0.07         0.13
nrc_A_mean                                  0.04        1.00        0.41               0.07               0.09                           0.12                           0.07                       0.49                                 -0.17                 0.02              0.14                           0.07                           0.07                      0.06                    0.07         0.04
nrc_D_mean                                  0.46        0.41        1.00              -0.01              -0.03                          -0.25                           0.30                       0.19                                 -0.04                -0.07              0.12                           0.05                          -0.05                     -0.02                   -0.00        -0.04
nrc_hit_count_log                           0.15        0.07       -0.01               1.00               0.44                           0.52                           0.27                       0.40                                  0.06                -0.25             -0.01                           0.32                           0.25                      0.15                    0.35         0.99
nrc_word_coverage                           0.08        0.09       -0.03               0.44               1.00                           0.32                           0.14                       0.17                                  0.06                 0.07              0.09                           0.14                           0.12                      0.07                    0.22         0.34
ctx_extreme_negative_fraction              -0.30        0.12       -0.25               0.52               0.32                           1.00                           0.02                       0.33                                  0.22                -0.06             -0.01                           0.13                           0.23                      0.14                    0.18         0.51
ctx_extreme_positive_fraction               0.79        0.07        0.30               0.27               0.14                           0.02                           1.00                       0.20                                  0.50                -0.01             -0.10                           0.16                           0.03                      0.01                    0.10         0.26
ctx_high_arousal_fraction                   0.16        0.49        0.19               0.40               0.17                           0.33                           0.20                       1.00                                  0.26                -0.10             -0.12                           0.14                           0.12                      0.09                    0.12         0.39
ctx_lexical_emotional_magnitude_mean        0.34       -0.17       -0.04               0.06               0.06                           0.22                           0.50                       0.26                                  1.00                 0.06             -0.14                           0.12                           0.06                      0.04                    0.05         0.07
exclamation_density                         0.01        0.02       -0.07              -0.25               0.07                          -0.06                          -0.01                      -0.10                                  0.06                 1.00             -0.14                          -0.09                          -0.02                     -0.01                   -0.01        -0.27
question_density                           -0.10        0.14        0.12              -0.01               0.09                          -0.01                          -0.10                      -0.12                                 -0.14                -0.14              1.00                          -0.02                           0.02                      0.00                   -0.03        -0.05
native_positive_frame_density               0.13        0.07        0.05               0.32               0.14                           0.13                           0.16                       0.14                                  0.12                -0.09             -0.02                           1.00                           0.08                      0.05                    0.14         0.31
native_negative_frame_density              -0.06        0.07       -0.05               0.25               0.12                           0.23                           0.03                       0.12                                  0.06                -0.02              0.02                           0.08                           1.00                      0.14                    0.12         0.25
en_confrontation_density                   -0.04        0.06       -0.02               0.15               0.07                           0.14                           0.01                       0.09                                  0.04                -0.01              0.00                           0.05                           0.14                      1.00                    0.08         0.15
en_intensifier_density                      0.07        0.07       -0.00               0.35               0.22                           0.18                           0.10                       0.12                                  0.05                -0.01             -0.03                           0.14                           0.12                      0.08                    1.00         0.34
log_n_words                                 0.13        0.04       -0.04               0.99               0.34                           0.51                           0.26                       0.39                                  0.07                -0.27             -0.05                           0.31                           0.25                      0.15                    0.34         1.00

Top corrélations avec nrc_V_mean : négatives={'nrc_V_fraction_below_040': -0.32, 'nrc_D_fraction_below_040': -0.3, 'ctx_extreme_negative_fraction': -0.3, 'glove_mean_27': -0.27, 'glove_mean_05': -0.24, 'native_nonascii_character_fraction': -0.18, 'quotation_density': -0.18, 'glove_mean_06': -0.17, 'en_negative_positive_frame_ratio': -0.17, 'glove_mean_48': -0.17, 'glove_mean_29': -0.16, 'ctx_arousal_mean_positive': -0.15}
   positives={'ctx_valence_abs_adjacent_change': 0.35, 'nrc_D_fraction_above_060': 0.37, 'nrc_D_median': 0.39, 'nrc_V_max': 0.45, 'nrc_D_mean': 0.46, 'ctx_valence_abs_neutral_q90': 0.47, 'nrc_V_mean_abs_neutral': 0.59, 'nrc_V_q10': 0.59, 'nrc_V_q90': 0.72, 'nrc_V_median': 0.75, 'ctx_extreme_positive_fraction': 0.79, 'nrc_V_fraction_above_060': 0.84}

Top corrélations avec nrc_A_mean : négatives={'nrc_A_fraction_below_040': -0.74, 'nrc_A_mean_abs_neutral': -0.39, 'nrc_D_fraction_below_040': -0.36, 'glove_mean_36': -0.26, 'ctx_arousal_abs_neutral_q90': -0.24, 'native_nonascii_character_fraction': -0.2, 'glove_mean_37': -0.18, 'glove_mean_33': -0.17, 'period_density': -0.17, 'ctx_lexical_emotional_magnitude_mean': -0.17, 'glove_mean_01': -0.14, 'glove_mean_38': -0.14}
   positives={'nrc_D_fraction_above_060': 0.31, 'ctx_positive_high_arousal_fraction': 0.31, 'ctx_arousal_mean_negative': 0.32, 'nrc_A_max': 0.33, 'nrc_D_q10': 0.39, 'nrc_D_mean': 0.41, 'nrc_A_fraction_above_060': 0.49, 'ctx_high_arousal_fraction': 0.49, 'ctx_arousal_mean_positive': 0.54, 'nrc_A_q90': 0.61, 'nrc_A_q10': 0.66, 'nrc_A_median': 0.76}

Corrélation longueur vs émotion par parlement :
- assemblee: corr(log_n_words, nrc_V_mean)=0.13 | corr(log_n_words, nrc_A_mean)=-0.01
- senat: corr(log_n_words, nrc_V_mean)=0.28 | corr(log_n_words, nrc_A_mean)=-0.17
- uk_commons: corr(log_n_words, nrc_V_mean)=-0.16 | corr(log_n_words, nrc_A_mean)=0.13
- us_congress: corr(log_n_words, nrc_V_mean)=-0.13 | corr(log_n_words, nrc_A_mean)=0.17

## Décalage train/test sur les variables clés
                                      train_mean  test_mean  train_std  shift_en_std
nrc_V_mean                                0.5599     0.5640     0.0639         0.064
nrc_A_mean                                0.4610     0.4593     0.0565        -0.030
nrc_D_mean                                0.5488     0.5468     0.0713        -0.028
nrc_hit_count_log                         3.1052     3.1275     1.3952         0.016
nrc_word_coverage                         0.6642     0.6754     0.1561         0.072
ctx_extreme_negative_fraction             0.0383     0.0425     0.0813         0.052
ctx_extreme_positive_fraction             0.1704     0.1759     0.1516         0.036
ctx_high_arousal_fraction                 0.0950     0.0990     0.1039         0.039
ctx_lexical_emotional_magnitude_mean      0.1569     0.1638     0.0559         0.124
exclamation_density                       1.7671     2.6331     6.8932         0.126
question_density                          1.1816     0.6915     3.4649        -0.141
native_positive_frame_density             0.0010     0.0010     0.0058         0.001
native_negative_frame_density             0.0006     0.0007     0.0059         0.005
en_confrontation_density                  0.0002     0.0003     0.0036         0.014
en_intensifier_density                    0.0040     0.0025     0.0453        -0.035
log_n_words                               3.5363     3.5511     1.3253         0.011

## x_Italia : (438394, 216)
période : 2006-04-28 00:00:00 -> 2022-09-28 00:00:00
variables clés présentes : ['nrc_V_mean', 'nrc_A_mean', 'nrc_D_mean', 'nrc_hit_count_log', 'nrc_word_coverage', 'ctx_extreme_negative_fraction', 'ctx_extreme_positive_fraction', 'ctx_high_arousal_fraction', 'ctx_lexical_emotional_magnitude_mean', 'exclamation_density', 'question_density', 'native_positive_frame_density', 'native_negative_frame_density', 'en_confrontation_density', 'en_intensifier_density', 'log_n_words']
nrc_V_mean                              0.5688
nrc_A_mean                              0.4717
nrc_D_mean                              0.5618
nrc_hit_count_log                       2.8110
nrc_word_coverage                       0.6519
ctx_extreme_negative_fraction           0.0253
ctx_extreme_positive_fraction           0.1792
ctx_high_arousal_fraction               0.1061
ctx_lexical_emotional_magnitude_mean    0.1498
exclamation_density                     0.5160
question_density                        0.7024
native_positive_frame_density           0.0000
native_negative_frame_density           0.0000
en_confrontation_density                0.0001
en_intensifier_density                  0.0013
log_n_words                             3.2079
