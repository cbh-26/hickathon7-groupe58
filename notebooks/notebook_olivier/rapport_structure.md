# Rapport de structure v2 – Hi!ckathon #7

train   x_train_final.csv      shape=(617749, 218) mem=1439 Mo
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
                                   col  fam   dtype  na%  n_unique                                                                     note zero%       mean      std     min       p1       p50      p99    max
                                    id meta   int64  0.0    617749                                                    valeurs non affichées                                                                     
                            clean_text meta  object  0.0    474507                                             texte : mots p50=29, p99=323                                                                     
                                  date meta  object  0.0      6554                                                    valeurs non affichées                                                                     
                                source meta  object  0.0         3 modalités : {'assemblee': 217474, 'senat': 217474, 'uk_commons': 182801}                                                                     
                      log_n_characters    A float64  0.0      2423                                                                            0.0      5.053    1.439   1.099    2.197      5.17    7.585  7.867
                          log_n_tokens    A float64  0.0       478                                                                            0.0      3.582    1.296  0.6931    1.099     3.611    5.971  6.263
                           log_n_words    A float64  0.0       428                                                                            0.0      3.377     1.34       0   0.6931     3.434    5.805  6.071
                       log_n_sentences    A float64  0.0        39                                                                            0.0      1.295    0.623  0.6931   0.6931     1.099     2.89  3.689
                      mean_word_length    A float64  0.0     36395                                                                            0.0      4.574   0.8784       0    2.667     4.554        9     20
                       std_word_length    A float64  0.0    247085                                                                            2.6      2.699   0.7464       0        0     2.795        4    8.5
                    median_word_length    A float64  0.0        32                                                                            0.0      3.885     1.03       0        2         4        9     20
                       max_word_length    A   int64  0.0        27                                                                            0.0      11.16    2.904       0        4        11       17     29
               mean_words_per_sentence    A float64  0.0      4183                                                                            0.0      14.78    10.31       0        1        13       46    217
                std_words_per_sentence    A float64  0.0     56902                                                                           38.7      5.581    6.637       0        0     2.944    25.51    163
                      type_token_ratio    A float64  0.0     10681                                                                            0.0     0.8388   0.1575       0      0.5    0.8596        1      1
                   hapax_type_fraction    A float64  0.0      4262                                                                            0.1     0.8727   0.1214       0   0.6111     0.875        1      1
               uppercase_word_fraction    A float64  0.0      2301                                                                           85.3   0.003572  0.01662       0        0         0  0.05882      1
                numeric_token_fraction    A float64  0.0      5141                                                                           69.0    0.01167  0.02741       0        0         0     0.12 0.6667
                      question_density    A float64  0.0      1739                                                                           74.5      1.456    3.927       0        0         0     12.5     50
                   exclamation_density    A float64  0.0      1312                                                                           83.3      2.485    8.065       0        0         0       50     50
                      ellipsis_density    A float64  0.0       851                                                                           94.8     0.1644    1.346       0        0         0    4.348    100
                        period_density    A float64  0.0      4650                                                                           23.1      5.474    6.785       0        0     3.782    33.33     50
                         comma_density    A float64  0.0      6312                                                                           37.5      3.304    3.528       0        0     2.963       15     50
                     semicolon_density    A float64  0.0      1367                                                                           94.4    0.06179   0.3729       0        0         0    1.587     20
                         colon_density    A float64  0.0      1976                                                                           88.0      0.174   0.7443       0        0         0     3.39     25
                          dash_density    A float64  0.0      3167                                                                           67.7     0.8527    2.036       0        0         0       10     50
                     quotation_density    A float64  0.0      6629                                                                           41.7      3.923      4.7       0        0     2.198       20  52.24
                   parenthesis_density    A float64  0.0      1506                                                                           93.4     0.2699    1.987       0        0         0    6.061     50
          repeated_punctuation_density    A float64  0.0       688                                                                           98.4    0.04889   0.6588       0        0         0    1.042    100
                      question_present    A   int64  0.0         2                                                                           74.5     0.2548   0.4357       0        0         0        1      1
                   exclamation_present    A   int64  0.0         2                                                                           83.3     0.1667   0.3727       0        0         0        1      1
              interruption_cue_present    A   int64  0.0         2                                                                           99.5    0.00535  0.07295       0        0         0        0      1
                negation_word_fraction    A float64  0.0      2528                                                                           60.4    0.01624  0.05585       0        0         0      0.2      1
                     nrc_hit_count_log    B float64  0.0       341                                                                            1.0      2.942    1.399       0        0     3.045    5.455  6.159
                     nrc_word_coverage    B float64  0.0     10770                                                                            1.0     0.6708   0.1694       0        0    0.7059        1      1
                            nrc_V_mean    B float64  0.0    267780                                                                            0.0      0.553  0.06767       0   0.3635    0.5533   0.7721      1
                             nrc_V_std    B float64  0.0    399693                                                                            7.5     0.1189  0.05513       0        0    0.1338   0.2305  0.479
                             nrc_V_min    B float64  0.0       905                                                                            0.6     0.3029    0.178       0   0.0115     0.315     0.75      1
                             nrc_V_max    B float64  0.0       793                                                                            0.0     0.7993   0.1639       0     0.43     0.844        1      1
                          nrc_V_median    B float64  0.0      2744                                                                            0.0     0.5226  0.06786       0   0.3635       0.5   0.8055      1
                             nrc_V_q10    B float64  0.0     12013                                                                            0.0      0.443  0.08986       0    0.177    0.4489     0.75      1
                             nrc_V_q90    B float64  0.0     11890                                                                            0.0     0.7032   0.1146       0     0.43    0.7364    0.906      1
              nrc_V_fraction_below_040    B float64  0.0      4939                                                                           41.1    0.07228   0.1104       0        0   0.04762      0.5      1
              nrc_V_fraction_above_060    B float64  0.0      6962                                                                           19.7     0.2859   0.1996       0        0    0.3009        1      1
                nrc_V_mean_abs_neutral    B float64  0.0    268374                                                                            1.9      0.102  0.05154       0        0     0.102    0.317    0.5
                            nrc_A_mean    B float64  0.0    274108                                                                            0.0     0.4574  0.06184       0     0.23    0.4662    0.597      1
                             nrc_A_std    B float64  0.0    403654                                                                            7.4    0.09971  0.04876       0        0    0.1139   0.1943  0.448
                             nrc_A_min    B float64  0.0       785                                                                            4.0     0.2516   0.1295       0        0      0.23    0.541      1
                             nrc_A_max    B float64  0.0       862                                                                            0.0      0.694   0.1836       0     0.23    0.7085        1      1
                          nrc_A_median    B float64  0.0      2409                                                                            0.0     0.4712  0.06415       0     0.23       0.5    0.588      1
                             nrc_A_q10    B float64  0.0     10582                                                                            0.0     0.3442  0.07978       0   0.1888    0.3336    0.553      1
                             nrc_A_q90    B float64  0.0     12626                                                                            0.0     0.5584  0.09844       0     0.23    0.5492   0.7902      1
              nrc_A_fraction_below_040    B float64  0.0      6679                                                                           14.7     0.2839   0.2139       0        0    0.2609        1      1
              nrc_A_fraction_above_060    B float64  0.0      4782                                                                           35.7    0.08465   0.1085       0        0   0.07075      0.5      1
                nrc_A_mean_abs_neutral    B float64  0.0    254976                                                                            1.7    0.09057  0.04951       0        0   0.08767     0.27    0.5
                            nrc_D_mean    B float64  0.0    264506                                                                            0.0     0.5414  0.07735       0     0.25     0.549   0.7205      1
                             nrc_D_std    B float64  0.0    400351                                                                            7.4     0.1201  0.05038       0        0    0.1324   0.2315 0.3925
                             nrc_D_min    B float64  0.0       888                                                                            0.0     0.3182   0.1361       0   0.0405     0.276   0.6665      1
                             nrc_D_max    B float64  0.0       852                                                                            0.0     0.7938   0.1654       0     0.25      0.85        1      1
                          nrc_D_median    B float64  0.0      2720                                                                            0.0     0.5158  0.07359       0     0.25     0.508    0.731      1
                             nrc_D_q10    B float64  0.0     10499                                                                            0.0     0.4185  0.08625       0    0.241     0.414   0.6715      1
                             nrc_D_q90    B float64  0.0     13271                                                                            0.0     0.6948   0.1216       0     0.25    0.7222   0.8775      1
              nrc_D_fraction_below_040    B float64  0.0      4973                                                                           29.2     0.1367   0.2025       0        0   0.09184        1      1
              nrc_D_fraction_above_060    B float64  0.0      6737                                                                           11.4     0.2929   0.1705       0        0    0.2857        1      1
                nrc_D_mean_abs_neutral    B float64  0.0    264221                                                                            1.8     0.1088  0.05052       0        0    0.1008   0.2847    0.5
                         glove_mean_00    D float64  0.0    441201                                                                            0.0     0.2734   0.1567  -1.821   -0.251    0.2941   0.6156  2.086
                         glove_mean_01    D float64  0.0    445909                                                                            0.0     0.1176   0.1535   -2.25  -0.3502    0.1172   0.5523  1.849
                         glove_mean_02    D float64  0.0    446717                                                                            0.0   -0.07256   0.1767  -2.309  -0.5977   -0.0745   0.3728   2.04
                         glove_mean_03    D float64  0.0    445732                                                                            0.0   -0.08637   0.1529  -2.176  -0.4949  -0.09436   0.2834  2.089
                         glove_mean_04    D float64  0.0    440794                                                                            0.0     0.3584   0.1658   -2.32 -0.07631    0.3538    0.772  1.978
                         glove_mean_05    D float64  0.0    445220                                                                            0.0     0.1389   0.1843  -2.452  -0.5252    0.1551   0.5753  2.423
                         glove_mean_06    D float64  0.0    441965                                                                            0.0    -0.2731   0.1771  -2.005  -0.6874   -0.2903   0.3116  2.466
                         glove_mean_07    D float64  0.0    446416                                                                            0.0    -0.1056    0.165  -2.116  -0.5268   -0.1186   0.4217  1.773
                         glove_mean_08    D float64  0.0    446378                                                                            0.0    -0.1239   0.1657  -2.537  -0.6095    -0.125   0.3284  2.309
                         glove_mean_09    D float64  0.0    446225                                                                            0.0    -0.1274   0.2108  -2.596    -0.64   -0.1307   0.6015  2.341
                         glove_mean_10    D float64  0.0    447336                                                                            0.0  -0.006412   0.1392  -1.816  -0.4346  0.007086   0.3234  1.538
                         glove_mean_11    D float64  0.0    446494                                                                            0.0    0.09908   0.1844  -2.205  -0.3222   0.08559   0.7033  1.985
                         glove_mean_12    D float64  0.0    441588                                                                            0.0    -0.3044   0.1794  -1.733   -0.777   -0.2976   0.2194  1.966
                         glove_mean_13    D float64  0.0    444418                                                                            0.0     -0.111   0.1441  -2.274  -0.4571   -0.1196   0.3438  2.199
                         glove_mean_14    D float64  0.0    442325                                                                            0.0     0.3483   0.1894  -1.839  -0.1504    0.3394    0.943  2.279
                         glove_mean_15    D float64  0.0    444098                                                                            0.0     0.1942   0.1536  -1.797  -0.2251    0.2086   0.6063  1.775
                         glove_mean_16    D float64  0.0    445820                                                                            0.0     0.1031   0.1557  -2.343  -0.3319    0.1153   0.5098  2.197
                         glove_mean_17    D float64  0.0    446257                                                                            0.0    -0.1433    0.194  -1.946  -0.7899   -0.1221   0.2842  2.036
                         glove_mean_18    D float64  0.0    445554                                                                            0.0    -0.1434   0.1808  -2.629  -0.6669   -0.1525    0.395  1.755
                         glove_mean_19    D float64  0.0    441959                                                                            0.0    -0.3468   0.1681  -2.114   -0.816   -0.3443   0.1228  2.417
                         glove_mean_20    D float64  0.0    446763                                                                            0.0    0.04375   0.1833  -2.395  -0.5832   0.05744   0.4483  2.553
                         glove_mean_21    D float64  0.0    446752                                                                            0.0     0.1002   0.1782  -1.984  -0.2614   0.09505   0.6998  1.964
                         glove_mean_22    D float64  0.0    445230                                                                            0.0      0.156    0.169  -1.988  -0.2144    0.1513   0.6737  2.808
                         glove_mean_23    D float64  0.0    446327                                                                            0.0   -0.09504   0.1472  -2.289  -0.4376  -0.09713   0.3934   2.35
                         glove_mean_24    D float64  0.0    446952                                                                            0.0     0.1199   0.2033  -1.832  -0.2939    0.1043   0.8108  2.109
                         glove_mean_25    D float64  0.0    425783                                                                            0.0     -1.563   0.3052  -2.941   -2.038    -1.595   -0.495  1.704
                         glove_mean_26    D float64  0.0    441658                                                                            0.0    -0.3402   0.2045  -2.229   -1.029   -0.3224   0.1638  2.031
                         glove_mean_27    D float64  0.0    447426                                                                            0.0     0.0231   0.1618   -1.83  -0.3068  0.004891   0.5043  1.923
                         glove_mean_28    D float64  0.0    446938                                                                            0.0      0.049   0.2733  -2.197   -0.583   0.07074   0.8366   2.06
                         glove_mean_29    D float64  0.0    446547                                                                            0.0    -0.1144   0.2425  -1.967  -0.8064   -0.1042   0.4659  1.934
                         glove_mean_30    D float64  0.0    412366                                                                            0.0      3.077   0.4648  -1.958    1.342     3.221    3.694  4.366
                         glove_mean_31    D float64  0.0    446255                                                                            0.0    0.08844   0.2159  -1.984  -0.4004    0.1093   0.6766   1.91
                         glove_mean_32    D float64  0.0    442225                                                                            0.0    -0.3812   0.2114  -2.309   -1.048    -0.379   0.2485   1.82
                         glove_mean_33    D float64  0.0    441191                                                                            0.0    -0.3657   0.2109  -2.472  -0.9212   -0.3911   0.2749   2.57
                         glove_mean_34    D float64  0.0    447550                                                                            0.0   -0.02968   0.1522  -2.468   -0.464 -0.008881   0.3741  1.647
                         glove_mean_35    D float64  0.0    445555                                                                            0.0    -0.1788   0.1866  -2.136  -0.8496   -0.1482   0.2162  1.891
                         glove_mean_36    D float64  0.0    446228                                                                            0.0     0.1479   0.1723  -1.903  -0.2123    0.1156   0.6404   2.01
                         glove_mean_37    D float64  0.0    446171                                                                            0.0    0.07303   0.1581  -2.966   -0.334     0.082   0.4855  1.756
                         glove_mean_38    D float64  0.0    447478                                                                            0.0  -0.006011   0.1639  -2.686  -0.4885 -0.008571   0.4091  2.015
                         glove_mean_39    D float64  0.0    445685                                                                            0.0    -0.1338   0.1508  -1.921  -0.6039   -0.1244   0.2461  1.978
                         glove_mean_40    D float64  0.0    443367                                                                            0.0    -0.1666   0.1596  -1.697  -0.5149   -0.1945   0.3431  2.039
                         glove_mean_41    D float64  0.0    447234                                                                            0.0    0.06428   0.1469  -1.869  -0.3075   0.04781   0.5179   2.08
                         glove_mean_42    D float64  0.0    447199                                                                            0.0 -0.0006155   0.1561  -2.148  -0.4079  0.004783   0.4297  2.289
                         glove_mean_43    D float64  0.0    445743                                                                            0.0     0.1212   0.1895  -2.069  -0.4196      0.14   0.6111   1.93
                         glove_mean_44    D float64  0.0    445889                                                                            0.0    -0.1611   0.1729  -2.323  -0.6059   -0.1528    0.286  1.763
                         glove_mean_45    D float64  0.0    446302                                                                            0.0    0.08863   0.1248  -2.206  -0.3308   0.08616   0.4157  2.068
                         glove_mean_46    D float64  0.0    442902                                                                            0.0    -0.2595   0.1596  -2.188  -0.6758   -0.2635   0.2465  2.286
                         glove_mean_47    D float64  0.0    446645                                                                            0.0    0.06222   0.2417  -2.106  -0.7085   0.08537   0.8687    2.1
                         glove_mean_48    D float64  0.0    447601                                                                            0.0    0.04529   0.1611  -1.602  -0.2627   0.01738   0.6835  2.181
                         glove_mean_49    D float64  0.0    447317                                                                            0.0    0.01934   0.2096  -1.906  -0.4294   -0.0109   0.8279   2.02
         native_first_singular_density    F float64  0.0      3276                                                                           57.6    0.01929  0.04084       0        0         0      0.2      1
           native_first_plural_density    F float64  0.0      3000                                                                           70.0   0.009416   0.0254       0        0         0   0.1111      1
          native_second_person_density    F float64  0.0      2143                                                                           86.1    0.00674  0.02969       0        0         0   0.1667      1
           native_third_person_density    F float64  0.0      3232                                                                           57.8    0.01617  0.03688       0        0         0      0.2      1
              native_negations_density    F float64  0.0      3041                                                                           61.1     0.0194  0.06233       0        0         0     0.25      1
             native_obligation_density    F float64  0.0      1431                                                                           86.8    0.00214 0.009441       0        0         0  0.03509    0.5
            native_possibility_density    F float64  0.0      1510                                                                           82.9   0.002898  0.01142       0        0         0   0.0396      1
            native_uncertainty_density    F float64  0.0       741                                                                           95.6  0.0006465 0.008113       0        0         0  0.01562      1
              native_certainty_density    F float64  0.0       835                                                                           94.2   0.001135  0.01932       0        0         0  0.01786      1
               native_contrast_density    F float64  0.0      1634                                                                           76.3   0.004516  0.01728       0        0         0     0.05      1
                  native_cause_density    F float64  0.0      1441                                                                           80.6   0.003664  0.01402       0        0         0     0.05      1
            native_conditional_density    F float64  0.0      1446                                                                           82.7   0.003602  0.02603       0        0         0  0.04545      1
         native_positive_frame_density    F float64  0.0      1072                                                                           94.2  0.0008825 0.006066       0        0         0  0.02083    0.5
         native_negative_frame_density    F float64  0.0       960                                                                           95.3  0.0006926 0.006719       0        0         0  0.01613      1
                native_address_density    F float64  0.0      1693                                                                           83.8   0.007161  0.03354       0        0         0   0.1667      1
                   native_applause_cue    F   int64  0.0         2                                                                           99.7   0.003442  0.05856       0        0         0        0      1
                   native_laughter_cue    F   int64  0.0         2                                                                           99.9  0.0005018   0.0224       0        0         0        0      1
               native_interruption_cue    F   int64  0.0         2                                                                           99.9  0.0006281  0.02505       0        0         0        0      1
        native_bracketed_stage_density    F float64  0.0      1256                                                                           93.6    0.00195  0.01563       0        0         0  0.04348      1
         native_square_bracket_density    F float64  0.0       703                                                                           99.9  5.786e-06 0.000213       0        0         0        0   0.04
       native_quote_character_fraction    F float64  0.0      6791                                                                           92.5  0.0005012  0.00384       0        0         0 0.009804 0.3333
            native_punctuation_entropy    F float64  0.0     52823                                                                           17.1     0.7534   0.3512      -0        0    0.9063        1      1
     native_question_sentence_fraction    F float64  0.0       168                                                                           74.5     0.1558   0.3187       0        0         0        1      1
  native_exclamation_sentence_fraction    F float64  0.0       107                                                                           83.3     0.1285   0.3203       0        0         0        1      1
          native_question_last_quarter    F float64  0.0        42                                                                           78.9     0.1894   0.3789       0        0         0        1      1
       native_exclamation_last_quarter    F float64  0.0        26                                                                           85.8     0.1341   0.3357       0        0         0        1      1
    native_nonascii_character_fraction    F float64  0.0     30606                                                                           42.8    0.01971  0.02289       0        0   0.01786      0.1 0.6774
       native_digit_character_fraction    F float64  0.0     26744                                                                           69.0    0.00697  0.01882       0        0         0  0.08108    0.8
             native_long_word_fraction    F float64  0.0      7626                                                                           20.6     0.1017    0.104       0        0   0.09091      0.5      1
        native_titlecase_word_fraction    F float64  0.0      9960                                                                            3.3     0.1916   0.1872       0        0    0.1319        1      1
         native_word_bigram_repetition    F float64  0.0      8488                                                                           58.8    0.02424  0.04076       0        0         0   0.1667 0.7624
           native_sentence_length_skew    F float64  0.0    159397                                                                           57.1     0.1633   0.4647  -2.213  -0.7917         0    1.726  4.947
      native_char_punctuation_fraction    F float64  0.0     37599                                                                            0.0    0.04316  0.02957       0 0.009294   0.03521   0.1667      1
                   native_end_question    F   int64  0.0         2                                                                           80.8      0.192   0.3939       0        0         0        1      1
                native_end_exclamation    F   int64  0.0         2                                                                           86.7     0.1327   0.3392       0        0         0        1      1
         native_question_first_quarter    F float64  0.0        34                                                                           98.2    0.01188  0.09768       0        0         0      0.5      1
      native_exclamation_first_quarter    F float64  0.0        26                                                                           98.5    0.01086  0.09496       0        0         0      0.5      1
                  en_pronoun_i_density    G float64  0.0      3341                                                                           55.9     0.0209  0.04139       0        0         0      0.2      1
                 en_pronoun_we_density    G float64  0.0      3104                                                                           69.2    0.01045  0.02812       0        0         0    0.125      1
                en_pronoun_you_density    G float64  0.0      2228                                                                           85.6   0.007619  0.03416       0        0         0   0.1667      1
               en_pronoun_they_density    G float64  0.0      2446                                                                           80.4   0.004494  0.01722       0        0         0  0.05882    0.5
                 en_possessive_density    G float64  0.0      2461                                                                           64.2    0.01012  0.02348       0        0         0      0.1      1
                   en_negation_density    G float64  0.0      2339                                                                           56.8    0.02079  0.06262       0        0         0     0.25      1
                    en_hedging_density    G float64  0.0      1324                                                                           87.2   0.002118   0.0117       0        0         0  0.03333      1
                  en_certainty_density    G float64  0.0       840                                                                           93.1   0.003773  0.05232       0        0         0  0.02439      1
                 en_obligation_density    G float64  0.0      1751                                                                           78.9   0.004291  0.01441       0        0         0  0.06667    0.5
                 en_permission_density    G float64  0.0      1330                                                                           83.1   0.002856  0.01143       0        0         0     0.04      1
                     en_future_density    G float64  0.0      2243                                                                           70.0   0.008977  0.02376       0        0         0    0.125      1
                       en_past_density    G float64  0.0      2363                                                                           78.9   0.006752  0.02594       0        0         0   0.1304      1
                en_conditional_density    G float64  0.0      1321                                                                           83.9   0.002677   0.0102       0        0         0  0.04167      1
                   en_contrast_density    G float64  0.0      1379                                                                           77.8   0.003973  0.01556       0        0         0  0.04545      1
                     en_causal_density    G float64  0.0      1288                                                                           83.0   0.002806  0.01167       0        0         0  0.03947      1
                en_consequence_density    G float64  0.0       995                                                                           90.2    0.00151 0.008148       0        0         0  0.02941    0.5
                   en_additive_density    G float64  0.0      3270                                                                           52.2    0.01726  0.02949       0        0         0   0.1111      1
             en_positive_frame_density    G float64  0.0      1271                                                                           88.2   0.001994  0.01142       0        0         0  0.03279      1
             en_negative_frame_density    G float64  0.0       985                                                                           94.5  0.0008531 0.008353       0        0         0  0.01786      1
                     en_thanks_density    G float64  0.0       902                                                                           93.9   0.001841   0.0194       0        0         0  0.02632      1
              en_confrontation_density    G float64  0.0       631                                                                           98.5  0.0002266 0.004032       0        0         0 0.005747      1
                en_cooperation_density    G float64  0.0      1069                                                                           89.3   0.003238  0.01732       0        0         0      0.1    0.5
                   en_evidence_density    G float64  0.0      1358                                                                           91.2   0.001428 0.008834       0        0         0  0.02857      1
                 en_comparison_density    G float64  0.0      1920                                                                           85.4   0.003439   0.0182       0        0         0  0.05128      1
             en_polite_address_density    G float64  0.0      3653                                                                           73.5     0.0199  0.05317       0        0         0   0.2222      1
                   en_emphasis_density    G float64  0.0       924                                                                           91.2   0.004514  0.05718       0        0         0  0.02778      1
                en_intensifier_density    G float64  0.0      1124                                                                           88.5   0.004816   0.0532       0        0         0     0.04      1
                  en_downtoner_density    G float64  0.0       665                                                                           97.0  0.0003766 0.005083       0        0         0  0.01136      1
               en_negation_first_third    G float64  0.0       486                                                                           79.3     0.0184  0.08604       0        0         0   0.3333      1
                en_negation_last_third    G float64  0.0       493                                                                           77.5    0.02523  0.09261       0        0         0      0.5      1
                  en_hedge_first_third    G float64  0.0       310                                                                           95.1   0.002375  0.02235       0        0         0  0.05263      1
                   en_hedge_last_third    G float64  0.0       335                                                                           94.8   0.001937   0.0155       0        0         0  0.04762      1
         en_question_sentence_fraction    G float64  0.0       165                                                                           75.0     0.1563   0.3213       0        0         0        1      1
      en_exclamation_sentence_fraction    G float64  0.0       103                                                                           84.0     0.1268   0.3196       0        0         0        1      1
              en_question_last_quarter    G float64  0.0        43                                                                           79.1     0.1882   0.3782       0        0         0        1      1
           en_exclamation_last_quarter    G float64  0.0        28                                                                           86.3     0.1325   0.3359       0        0         0        1      1
             en_word_bigram_repetition    G float64  0.0      8858                                                                           56.6    0.02869  0.04799       0        0         0    0.184 0.9958
      en_negative_positive_frame_ratio    G float64  0.0        43                                                                            0.0     0.4875  0.07251 0.07692     0.25       0.5   0.6667 0.9167
    ctx_negative_high_arousal_fraction    H float64  0.0      2839                                                                           62.3    0.01965  0.06118       0        0         0      0.2      1
    ctx_positive_high_arousal_fraction    H float64  0.0      3676                                                                           45.6    0.04494  0.07395       0        0   0.02273   0.3333      1
         ctx_extreme_negative_fraction    H float64  0.0      3678                                                                           51.1    0.03998   0.0894       0        0         0      0.5      1
         ctx_extreme_positive_fraction    H float64  0.0      5927                                                                           27.8     0.1589   0.1606       0        0    0.1515        1      1
             ctx_high_arousal_fraction    H float64  0.0      4782                                                                           35.7    0.08465   0.1085       0        0   0.07075      0.5      1
          ctx_valence_std_high_arousal    H float64  0.0    244510                                                                           50.9    0.09172   0.1083       0        0         0    0.334 0.4905
             ctx_arousal_mean_negative    H float64  0.0     71324                                                                            0.1     0.4995  0.09678       0     0.26       0.5    0.826      1
             ctx_arousal_mean_positive    H float64  0.0    170332                                                                            0.0      0.469  0.06689       0    0.286    0.4732    0.666      1
           ctx_valence_abs_neutral_q90    H float64  0.0     17508                                                                            1.9     0.2348   0.1004       0        0    0.2591   0.4144    0.5
           ctx_arousal_abs_neutral_q90    H float64  0.0     17508                                                                            1.7     0.1914  0.07892       0        0    0.2085   0.3402    0.5
  ctx_lexical_emotional_magnitude_mean    H float64  0.0    411799                                                                            1.5     0.1539  0.06191       0        0     0.155   0.3393  0.669
       ctx_valence_abs_adjacent_change    H float64  0.0    257075                                                                            7.5     0.1349  0.07132       0        0     0.141    0.396  0.958
       ctx_arousal_abs_adjacent_change    H float64  0.0    252627                                                                            7.4     0.1124  0.06179       0        0    0.1205   0.2893  0.896
                ctx_emotional_run_mean    H float64  0.0      1978                                                                           16.7      1.107   0.5762       0        0      1.24      2.2      9
                 ctx_emotional_run_max    H   int64  0.0        14                                                                           16.7      2.098    1.516       0        0         2        6     13
ctx_emotional_word_density_first_third    H float64  0.0      2831                                                                           30.7     0.2181   0.2152       0        0    0.2174        1      1
 ctx_emotional_word_density_last_third    H float64  0.0      2592                                                                           33.7       0.19   0.1631       0        0    0.2121   0.5625      1
          ctx_emotional_first_last_gap    H float64  0.0      3323                                                                           33.9   -0.02808   0.2481      -1       -1         0      0.5      1
       ctx_negation_scope_hit_fraction    H float64  0.0      4325                                                                           61.6    0.04377   0.1003       0        0         0      0.5      1
  ctx_negation_scope_positive_fraction    H float64  0.0      2185                                                                           72.6    0.01327  0.04812       0        0         0   0.1818      1
  ctx_negation_scope_negative_fraction    H float64  0.0      1297                                                                           84.0   0.005431  0.02862       0        0         0  0.09524      1
       ctx_negation_scope_valence_mean    H float64  0.0     40168                                                                            0.0     0.5176  0.06504       0   0.3427       0.5   0.7452      1
       ctx_negation_scope_arousal_mean    H float64  0.0     39575                                                                            0.0     0.4813   0.0565       0    0.258       0.5    0.608      1
    ctx_intensifier_scope_hit_fraction    H float64  0.0      1779                                                                           88.9   0.005395  0.02915       0        0         0  0.09375      1
  ctx_intensifier_scope_magnitude_mean    H float64  0.0      9646                                                                           89.2    0.01912  0.06338       0        0         0    0.316    0.5
   ctx_before_exclamation_arousal_mean    H float64  0.0     13543                                                                            0.0     0.4944  0.03849       0     0.33       0.5    0.594      1
       ctx_after_question_valence_mean    H float64  0.0     16997                                                                            0.0     0.5065  0.03448       0   0.4507       0.5    0.677      1
      ctx_mixed_valence_local_fraction    H float64  0.0      1732                                                                           62.2    0.02565  0.06148       0        0         0     0.25      1

## Doublons de texte
- train: 474,507 textes uniques / 617,749 lignes | lignes en doublon : 24.9%
  par parlement : {'assemblee': 0.28, 'senat': 0.39, 'uk_commons': 0.046}
  longueur médiane des doublons : 7 mots (vs 56 pour les uniques)
- test: 307,663 textes uniques / 372,812 lignes | lignes en doublon : 19.6%
  par parlement : {'assemblee': 0.241, 'senat': 0.347, 'uk_commons': 0.058, 'us_congress': 0.139}
  longueur médiane des doublons : 7 mots (vs 57 pour les uniques)
- italia: 303,097 textes uniques / 438,394 lignes | lignes en doublon : 34.3%
  longueur médiane des doublons : 7 mots (vs 48 pour les uniques)
- textes du test déjà présents dans le train : 0.0%

## Template : (372812, 3), colonnes=['id', 'valence_chunks_weighted_mean', 'arousal_chunks_weighted_mean']
- train: id min=0 max=617748 | uniques=True | part des id dans le template=0.000
- test: id min=869896 max=1242707 | uniques=True | part des id dans le template=1.000
- sample: id min=31 max=869721 | uniques=True | part des id dans le template=0.000
  template ⊂ test ? 1.000

## Parlements
- train: {'assemblee': 217474, 'senat': 217474, 'uk_commons': 182801}
- test: {'assemblee': 93203, 'senat': 93203, 'uk_commons': 93203, 'us_congress': 93203}
- sample: {'uk_commons': 2613, 'senat': 2498, 'us_congress': 2446, 'assemblee': 2443}

## Période par parlement (train)
dates non parsées : 0.000%
               min  median     max   count
source                                    
assemblee   2007.0  2016.0  2024.0  217471
senat       1996.0  2011.0  2026.0  217474
uk_commons  1988.0  2003.0  2016.0  182801

Discours par année et parlement (train) :
source  assemblee  senat  uk_commons
date                                
1988.0          0      0         854
1989.0          0      0        7291
1990.0          0      0        7356
1991.0          0      0        6824
1992.0          0      0        5122
1993.0          0      0        6660
1994.0          0      0        5894
1995.0          0      0        5814
1996.0          0   3094        6007
1997.0          0   4176        4670
1998.0          0   4667        6711
1999.0          0   6407        6131
2000.0          0   6749        7017
2001.0          0   5901        5719
2002.0          0   5091        5976
2003.0          0   8870        6733
2004.0          0   8392        6558
2005.0          0   8222        5646
2006.0          0   8841        6448
2007.0       4943   5280        6384
2008.0       9976   7427        7030
2009.0      13136  10863        6342
2010.0      11260   9994        7853
2011.0       9460   7796        9145
2012.0       7274   4518        8047
2013.0      17238   9742        8720
2014.0      12520   6772        7844
2015.0      12863   9798        7469
2016.0      11011   7670         536
2017.0       8573   3758           0
2018.0      19351   8211           0
2019.0      13780   8272           0
2020.0      15258   6263           0
2021.0      14829   8380           0
2022.0      10011   5687           0
2023.0      18408   8942           0
2024.0       7580   5198           0
2025.0          0   9314           0
2026.0          0   3179           0

Période par parlement (test) :
                min  median     max  count
source                                    
assemblee    2007.0  2016.0  2024.0  93200
senat        1996.0  2011.0  2026.0  93203
uk_commons   1988.0  2006.0  2019.0  93203
us_congress  1994.0  2005.0  2024.0  93203

## Longueur (mots, texte source) par parlement
               count  mean   std  min   10%   50%    90%    max
source                                                         
assemblee   217474.0  49.0  68.0  1.0   4.0  15.0  147.0  426.0
senat       217474.0  52.0  74.0  1.0   4.0  11.0  168.0  392.0
uk_commons  182801.0  88.0  77.0  1.0  13.0  69.0  188.0  428.0
Discours de moins de 5 mots : {'assemblee': 0.114, 'senat': 0.116, 'uk_commons': 0.024}

## Manquants : 11 colonnes avec NA -> {'ctx_emotional_first_last_gap': 0.0, 'ctx_negation_scope_hit_fraction': 0.0, 'ctx_negation_scope_positive_fraction': 0.0, 'ctx_negation_scope_negative_fraction': 0.0, 'ctx_negation_scope_valence_mean': 0.0, 'ctx_negation_scope_arousal_mean': 0.0, 'ctx_intensifier_scope_hit_fraction': 0.0, 'ctx_intensifier_scope_magnitude_mean': 0.0, 'ctx_before_exclamation_arousal_mean': 0.0, 'ctx_after_question_valence_mean': 0.0, 'ctx_mixed_valence_local_fraction': 0.0}
Part de nrc_V_mean == 0.5 (fallback « aucun mot NRC ») par parlement : {'assemblee': 0.022, 'senat': 0.027, 'uk_commons': 0.005}
GloVe tout à zéro (aucun mot connu) par parlement : {'assemblee': 0.001, 'senat': 0.0, 'uk_commons': 0.0}

## Moyennes des variables clés par parlement (train)
source                                assemblee   senat  uk_commons
nrc_V_mean                               0.5497  0.5428      0.5690
nrc_A_mean                               0.4540  0.4537      0.4660
nrc_D_mean                               0.5323  0.5428      0.5506
nrc_hit_count_log                        2.6074  2.5755      3.7755
nrc_word_coverage                        0.6532  0.6432      0.7245
ctx_extreme_negative_fraction            0.0440  0.0338      0.0426
ctx_extreme_positive_fraction            0.1602  0.1245      0.1984
ctx_high_arousal_fraction                0.0849  0.0694      0.1024
ctx_lexical_emotional_magnitude_mean     0.1584  0.1398      0.1655
exclamation_density                      3.5267  3.5019      0.0345
question_density                         1.4046  1.7719      1.1413
native_positive_frame_density            0.0002  0.0001      0.0026
native_negative_frame_density            0.0007  0.0005      0.0009
en_confrontation_density                 0.0003  0.0002      0.0003
en_intensifier_density                   0.0049  0.0064      0.0028
log_n_words                              3.0960  3.0580      4.0902

Quantiles globaux :
                                         count    mean     std  min      1%     10%     50%     90%      99%      max
nrc_V_mean                            617749.0  0.5530  0.0677  0.0  0.3635  0.4980  0.5533  0.6152   0.7721   1.0000
nrc_A_mean                            617749.0  0.4574  0.0618  0.0  0.2300  0.4032  0.4662  0.5087   0.5970   1.0000
nrc_D_mean                            617749.0  0.5414  0.0774  0.0  0.2500  0.4835  0.5490  0.6050   0.7205   1.0000
nrc_hit_count_log                     617749.0  2.9418  1.3994  0.0  0.0000  1.0986  3.0445  4.7707   5.4553   6.1591
nrc_word_coverage                     617749.0  0.6708  0.1694  0.0  0.0000  0.4545  0.7059  0.8103   1.0000   1.0000
ctx_extreme_negative_fraction         617749.0  0.0400  0.0894  0.0  0.0000  0.0000  0.0000  0.0952   0.5000   1.0000
ctx_extreme_positive_fraction         617749.0  0.1589  0.1606  0.0  0.0000  0.0000  0.1515  0.3091   1.0000   1.0000
ctx_high_arousal_fraction             617749.0  0.0847  0.1085  0.0  0.0000  0.0000  0.0708  0.1892   0.5000   1.0000
ctx_lexical_emotional_magnitude_mean  617749.0  0.1539  0.0619  0.0  0.0000  0.0636  0.1550  0.2124   0.3393   0.6690
exclamation_density                   617749.0  2.4846  8.0645  0.0  0.0000  0.0000  0.0000  8.3333  50.0000  50.0000
question_density                      617749.0  1.4560  3.9268  0.0  0.0000  0.0000  0.0000  4.6512  12.5000  50.0000
native_positive_frame_density         617749.0  0.0009  0.0061  0.0  0.0000  0.0000  0.0000  0.0000   0.0208   0.5000
native_negative_frame_density         617749.0  0.0007  0.0067  0.0  0.0000  0.0000  0.0000  0.0000   0.0161   1.0000
en_confrontation_density              617749.0  0.0002  0.0040  0.0  0.0000  0.0000  0.0000  0.0000   0.0057   1.0000
en_intensifier_density                617749.0  0.0048  0.0532  0.0  0.0000  0.0000  0.0000  0.0046   0.0400   1.0000
log_n_words                           617749.0  3.3768  1.3402  0.0  0.6931  1.7918  3.4340  5.1475   5.8051   6.0707

## Corrélations Spearman entre variables clés
                                      nrc_V_mean  nrc_A_mean  nrc_D_mean  nrc_hit_count_log  nrc_word_coverage  ctx_extreme_negative_fraction  ctx_extreme_positive_fraction  ctx_high_arousal_fraction  ctx_lexical_emotional_magnitude_mean  exclamation_density  question_density  native_positive_frame_density  native_negative_frame_density  en_confrontation_density  en_intensifier_density  log_n_words
nrc_V_mean                                  1.00        0.02        0.42               0.22               0.22                          -0.20                           0.79                       0.18                                  0.31                 0.07             -0.08                           0.13                          -0.03                     -0.02                    0.11         0.19
nrc_A_mean                                  0.02        1.00        0.42               0.03               0.12                           0.09                           0.02                       0.45                                 -0.25                 0.04              0.20                           0.04                           0.06                      0.04                    0.06        -0.02
nrc_D_mean                                  0.42        0.42        1.00               0.01               0.08                          -0.22                           0.26                       0.12                                 -0.14                -0.04              0.21                           0.05                          -0.04                     -0.02                    0.02        -0.04
nrc_hit_count_log                           0.22        0.03        0.01               1.00               0.40                           0.55                           0.32                       0.47                                  0.06                -0.27              0.01                           0.26                           0.24                      0.13                    0.33         0.98
nrc_word_coverage                           0.22        0.12        0.08               0.40               1.00                           0.30                           0.24                       0.25                                  0.14                 0.06              0.05                           0.11                           0.09                      0.05                    0.19         0.27
ctx_extreme_negative_fraction              -0.20        0.09       -0.22               0.55               0.30                           1.00                           0.11                       0.39                                  0.26                -0.07             -0.03                           0.12                           0.22                      0.12                    0.19         0.53
ctx_extreme_positive_fraction               0.79        0.02        0.26               0.32               0.24                           0.11                           1.00                       0.25                                  0.51                 0.03             -0.11                           0.15                           0.05                      0.02                    0.12         0.30
ctx_high_arousal_fraction                   0.18        0.45        0.12               0.47               0.25                           0.39                           0.25                       1.00                                  0.26                -0.07             -0.11                           0.14                           0.14                      0.09                    0.15         0.46
ctx_lexical_emotional_magnitude_mean        0.31       -0.25       -0.14               0.06               0.14                           0.26                           0.51                       0.26                                  1.00                 0.10             -0.19                           0.12                           0.07                      0.03                    0.06         0.09
exclamation_density                         0.07        0.04       -0.04              -0.27               0.06                          -0.07                           0.03                      -0.07                                  0.10                 1.00             -0.20                          -0.09                          -0.02                      0.00                   -0.01        -0.30
question_density                           -0.08        0.20        0.21               0.01               0.05                          -0.03                          -0.11                      -0.11                                 -0.19                -0.20              1.00                           0.00                           0.02                     -0.00                   -0.03        -0.04
native_positive_frame_density               0.13        0.04        0.05               0.26               0.11                           0.12                           0.15                       0.14                                  0.12                -0.09              0.00                           1.00                           0.06                      0.04                    0.11         0.25
native_negative_frame_density              -0.03        0.06       -0.04               0.24               0.09                           0.22                           0.05                       0.14                                  0.07                -0.02              0.02                           0.06                           1.00                      0.12                    0.11         0.24
en_confrontation_density                   -0.02        0.04       -0.02               0.13               0.05                           0.12                           0.02                       0.09                                  0.03                 0.00             -0.00                           0.04                           0.12                      1.00                    0.06         0.13
en_intensifier_density                      0.11        0.06        0.02               0.33               0.19                           0.19                           0.12                       0.15                                  0.06                -0.01             -0.03                           0.11                           0.11                      0.06                    1.00         0.32
log_n_words                                 0.19       -0.02       -0.04               0.98               0.27                           0.53                           0.30                       0.46                                  0.09                -0.30             -0.04                           0.25                           0.24                      0.13                    0.32         1.00

Top corrélations avec nrc_V_mean : négatives={'nrc_D_fraction_below_040': -0.28, 'glove_mean_27': -0.28, 'ctx_arousal_mean_positive': -0.23, 'nrc_V_fraction_below_040': -0.21, 'native_char_punctuation_fraction': -0.21, 'ctx_extreme_negative_fraction': -0.2, 'type_token_ratio': -0.2, 'glove_mean_06': -0.2, 'hapax_type_fraction': -0.19, 'glove_mean_48': -0.19, 'glove_mean_29': -0.18, 'native_titlecase_word_fraction': -0.17}
   positives={'ctx_emotional_run_mean': 0.36, 'ctx_valence_abs_adjacent_change': 0.38, 'ctx_emotional_word_density_first_third': 0.4, 'nrc_D_mean': 0.42, 'ctx_valence_abs_neutral_q90': 0.51, 'nrc_V_max': 0.52, 'nrc_V_q10': 0.54, 'nrc_V_mean_abs_neutral': 0.59, 'nrc_V_median': 0.73, 'nrc_V_q90': 0.75, 'ctx_extreme_positive_fraction': 0.79, 'nrc_V_fraction_above_060': 0.83}

Top corrélations avec nrc_A_mean : négatives={'nrc_A_fraction_below_040': -0.75, 'nrc_A_mean_abs_neutral': -0.44, 'nrc_D_fraction_below_040': -0.39, 'ctx_arousal_abs_neutral_q90': -0.3, 'glove_mean_36': -0.29, 'period_density': -0.27, 'ctx_lexical_emotional_magnitude_mean': -0.25, 'glove_mean_33': -0.23, 'glove_mean_37': -0.22, 'en_polite_address_density': -0.22, 'native_nonascii_character_fraction': -0.21, 'glove_mean_38': -0.19}
   positives={'nrc_A_max': 0.32, 'glove_mean_47': 0.32, 'nrc_D_fraction_above_060': 0.32, 'nrc_A_min': 0.35, 'nrc_D_q10': 0.42, 'nrc_D_mean': 0.42, 'nrc_A_fraction_above_060': 0.45, 'ctx_high_arousal_fraction': 0.45, 'ctx_arousal_mean_positive': 0.51, 'nrc_A_q90': 0.59, 'nrc_A_q10': 0.68, 'nrc_A_median': 0.77}

Corrélation longueur vs émotion par parlement :
- assemblee: corr(log_n_words, nrc_V_mean)=0.12 | corr(log_n_words, nrc_A_mean)=-0.02
- senat: corr(log_n_words, nrc_V_mean)=0.29 | corr(log_n_words, nrc_A_mean)=-0.17
- uk_commons: corr(log_n_words, nrc_V_mean)=-0.16 | corr(log_n_words, nrc_A_mean)=0.13

## Décalage train/test sur les variables clés
                                      train_mean  test_mean  train_std  shift_en_std
nrc_V_mean                                0.5530     0.5640     0.0677         0.163
nrc_A_mean                                0.4574     0.4593     0.0618         0.030
nrc_D_mean                                0.5414     0.5468     0.0774         0.070
nrc_hit_count_log                         2.9418     3.1275     1.3994         0.133
nrc_word_coverage                         0.6708     0.6754     0.1694         0.028
ctx_extreme_negative_fraction             0.0400     0.0425     0.0894         0.028
ctx_extreme_positive_fraction             0.1589     0.1759     0.1606         0.105
ctx_high_arousal_fraction                 0.0847     0.0990     0.1085         0.132
ctx_lexical_emotional_magnitude_mean      0.1539     0.1638     0.0619         0.160
exclamation_density                       2.4846     2.6331     8.0645         0.018
question_density                          1.4560     0.6915     3.9268        -0.195
native_positive_frame_density             0.0009     0.0010     0.0061         0.019
native_negative_frame_density             0.0007     0.0007     0.0067        -0.005
en_confrontation_density                  0.0002     0.0003     0.0040         0.012
en_intensifier_density                    0.0048     0.0025     0.0532        -0.044
log_n_words                               3.3768     3.5511     1.3402         0.130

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
