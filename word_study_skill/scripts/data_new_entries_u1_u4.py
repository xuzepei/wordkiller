#!/usr/bin/env python3
"""Standard word-study entries for missing Unit 1-4 words and standalone review phrases."""

from __future__ import annotations

UNIT_1_TO_4_ENTRIES: dict[int, list[dict]] = {
    1: [
        {
            "term": "the Great Wall",
            "ipa": "/ðə ˌɡreɪt ˈwɔːl/",
            "stars": 4,
            "section": "Section A Part 1",
            "pos": [
                {
                    "heading": "专有名词 proper noun",
                    "senses": [
                        {
                            "en": "a famous ancient wall across northern China",
                            "zh": "长城",
                            "ex_en": "We climbed the Great Wall during the National Day holiday.",
                            "ex_zh": "我们在国庆假期爬了长城。",
                        }
                    ],
                    "notes": ["专有名词，首字母大写，前面通常加定冠词 the。"],
                }
            ],
            "phrases": [
                ("climb the Great Wall", "爬长城", "Many tourists climb the Great Wall every year.", "每年都有许多游客爬长城。"),
                ("visit the Great Wall", "参观长城", "My cousin hopes to visit the Great Wall next autumn.", "我表弟希望明年秋天参观长城。"),
            ],
            "word_family": ["great（形容词，伟大的；巨大的）+ wall（名词，墙）。"],
            "memory_tip": "the Great Wall 字面意为“伟大的城墙”，注意定冠词 the 和两个大写字母。",
        },
        {
            "term": "support",
            "ipa": "/səˈpɔːt/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 动词 verb",
                    "senses": [
                        {
                            "en": "to help or encourage someone, or agree with an idea",
                            "zh": "支持；帮助；援助",
                            "ex_en": "My parents always support my hobbies.",
                            "ex_zh": "我的父母总是支持我的爱好。",
                        }
                    ],
                    "verb_type": "及物动词；support sb/sth",
                    "forms": "support — supported — supported，规则变化",
                },
                {
                    "heading": "2. 名词 noun（不可数名词）",
                    "senses": [
                        {
                            "en": "help, encouragement, or approval given to someone",
                            "zh": "支持；帮助；援助",
                            "ex_en": "Thank you for your support during the match.",
                            "ex_zh": "感谢你在比赛期间的支持。",
                        }
                    ],
                    "countability": "不可数；作“支持”讲通常无复数",
                },
            ],
            "phrases": [
                ("support sb in sth", "在某事上支持某人", "Our teachers support us in joining school clubs.", "老师们支持我们参加学校社团。"),
                ("with the support of", "在……的支持下", "With the support of her family, she finished the race.", "在家人的支持下，她完成了比赛。"),
            ],
            "word_family": ["supporter（名词，支持者）；supportive（形容词，支持的）。"],
            "memory_tip": "sup-（在下面）+ port（支撑/搬运）→ 在底下托住，即“支持；援助”。",
        },
        {
            "term": "complete",
            "ipa": "/kəmˈpliːt/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 动词 verb",
                    "senses": [
                        {
                            "en": "to finish doing or making something",
                            "zh": "完成；结束",
                            "ex_en": "We need two more days to complete the project.",
                            "ex_zh": "我们还需要两天来完成这个项目。",
                        }
                    ],
                    "verb_type": "及物动词；complete + 名词/代词",
                    "forms": "complete — completed — completed，规则变化",
                },
                {
                    "heading": "2. 形容词 adjective",
                    "senses": [
                        {
                            "en": "having all parts; finished",
                            "zh": "完整的；完全的",
                            "ex_en": "Please write a complete sentence.",
                            "ex_zh": "请写一个完整的句子。",
                        }
                    ],
                    "comparison": "通常不用于比较级；副词形式为 completely",
                    "antonyms": "incomplete（不完整的）",
                },
            ],
            "phrases": [
                ("complete the task", "完成任务", "She worked hard to complete the task on time.", "她努力工作以按时完成任务。"),
                ("completely different", "完全不同的", "The two cities look completely different.", "这两座城市看起来完全不同。"),
            ],
            "word_family": ["completely（副词，完全地）；incomplete（形容词，不完整的）。"],
            "memory_tip": "complete 既可作动词“完成”，也可作形容词“完整的”，加 -ly 变副词 completely（完全地）。",
        },
        {
            "term": "worthwhile",
            "ipa": "/ˌwɜːθˈwaɪl/",
            "stars": 3,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "important, enjoyable, or useful enough to spend time or effort on",
                            "zh": "重要的；值得的；有价值的",
                            "ex_en": "Volunteering at the museum was a worthwhile experience.",
                            "ex_zh": "在博物馆做志愿服务是一次值得的经历。",
                        }
                    ],
                    "comparison": "more worthwhile；most worthwhile",
                    "antonyms": "worthless（无价值的）",
                }
            ],
            "phrases": [
                ("it is worthwhile to do sth", "做某事是值得的", "It is worthwhile to spend time reading good books.", "花时间读好书是值得的。"),
                ("a worthwhile trip", "一次值得的旅行", "Everyone agreed it was a worthwhile trip.", "大家都认为这是一次值得的旅行。"),
            ],
            "word_family": ["worth（形容词，值得的）+ while（名词，一段时间）。"],
            "memory_tip": "worth（值得）+ while（时间）→ 值得花时间的，即“值得的”。",
        },
        {
            "term": "forest",
            "ipa": "/ˈfɒrɪst/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数/不可数名词）",
                    "senses": [
                        {
                            "en": "a large area of land covered with many trees",
                            "zh": "森林；林区",
                            "ex_en": "Many wild animals live in the forest.",
                            "ex_zh": "许多野生动物生活在森林里。",
                        }
                    ],
                    "countability": "可数；forest → forests；泛指森林地带时偶作不可数",
                }
            ],
            "phrases": [
                ("in the forest", "在森林里", "We heard birds singing in the forest.", "我们听到鸟儿在森林里歌唱。"),
                ("protect the forest", "保护森林", "Everyone should help protect the forest.", "每个人都应该帮助保护森林。"),
            ],
            "word_family": ["rainforest（名词，雨林）；forestry（名词，林业）。"],
            "memory_tip": "把 forest 和 rainforest（热带雨林）配对记忆。",
        },
        {
            "term": "amazing",
            "ipa": "/əˈmeɪzɪŋ/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "very surprising and wonderful",
                            "zh": "令人惊奇的；极好的",
                            "ex_en": "The view from the top of the mountain was amazing.",
                            "ex_zh": "山顶的景色令人惊叹。",
                        }
                    ],
                    "comparison": "more amazing；most amazing",
                    "antonyms": "ordinary（普通的）；boring（无聊的）",
                }
            ],
            "phrases": [
                ("an amazing experience", "一次奇妙的经历", "Scuba diving was an amazing experience for me.", "水肺潜水对我来说是一次奇妙的经历。"),
                ("be amazed at", "对……感到惊奇", "We were amazed at the ancient buildings.", "我们对那些古建筑感到惊奇。"),
            ],
            "word_family": ["amaze（动词，使惊奇）；amazed（形容词，感到吃惊的）；amazement（名词，惊奇）。"],
            "memory_tip": "amazing 常修饰事物（令人惊奇的），amazed 常修饰人（感到吃惊的）。",
        },
        {
            "term": "coral",
            "ipa": "/ˈkɒrəl/",
            "stars": 2,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数/不可数名词）",
                    "senses": [
                        {
                            "en": "a hard, often pink or red substance formed by small sea animals, or a pinkish-red colour",
                            "zh": "珊瑚；珊瑚色",
                            "ex_en": "Divers saw colourful coral under the sea.",
                            "ex_zh": "潜水员在海底看到了五彩斑斓的珊瑚。",
                        }
                    ],
                    "countability": "作物质名词通常不可数；指不同种类的珊瑚时可数 corals",
                }
            ],
            "phrases": [
                ("coral reef", "珊瑚礁", "Warm oceans are home to many coral reefs.", "温暖的海洋是许多珊瑚礁的家园。"),
            ],
            "word_family": ["coral reef（珊瑚礁）；coral（形容词，珊瑚色的）。"],
            "memory_tip": "把 coral 和 scuba diving（水肺潜水）、coral reef（珊瑚礁）结合海洋场景记忆。",
        },
        {
            "term": "realize",
            "ipa": "/ˈriːəlaɪz/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to understand or become aware of a fact or situation",
                            "zh": "意识到；了解",
                            "ex_en": "I did not realize how late it was.",
                            "ex_zh": "我没有意识到已经这么晚了。",
                        },
                        {
                            "en": "to make a dream, hope, or plan happen",
                            "zh": "实现（梦想、愿望）",
                            "ex_en": "She worked hard to realize her dream.",
                            "ex_zh": "她努力工作以实现自己的梦想。",
                        },
                    ],
                    "verb_type": "及物动词；realize + 名词 / that 从句",
                    "forms": "realize — realized — realized，规则变化",
                }
            ],
            "phrases": [
                ("realize one's dream", "实现某人的梦想", "With hard work, you can realize your dream.", "通过努力，你可以实现自己的梦想。"),
                ("realize the importance of", "意识到……的重要性", "More people realize the importance of health.", "越来越多的人意识到健康的重要性。"),
            ],
            "word_family": ["real（形容词，真实的）；really（副词，真正地）；realization（名词，实现；领悟）。"],
            "memory_tip": "real（真实的）+ -ize（使……化）→ 使成真（实现）或在脑海中弄真实（意识到）。",
            "notes": ["英式拼写也常见 realise，美式常用 realize，考试中两者皆可。"],
        },
        # Standalone exam phrases for Unit 1
        {
            "term": "feel like",
            "ipa": "/fiːl laɪk/",
            "stars": 5,
            "section": "Section B Part 1",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "to want to have or do something",
                            "zh": "想要（做某事）",
                            "ex_en": "I did not feel like eating because I was sick.",
                            "ex_zh": "因为不舒服，我不想吃东西。",
                        },
                        {
                            "en": "to give you a particular feeling or impression",
                            "zh": "感觉像……",
                            "ex_en": "It felt like I was walking inside a palace.",
                            "ex_zh": "感觉就像我正行走在一座宫殿里。",
                        },
                    ],
                    "notes": ["表示“想做某事”时固定接名词或动名词：`feel like doing sth`。"],
                }
            ],
            "phrases": [
                ("feel like eating", "想吃东西", "Do you feel like eating some hot soup?", "你想喝点热汤吗？"),
                ("feel like doing sth", "想要做某事", "I feel like taking a walk after dinner.", "晚饭后我想去散散步。"),
            ],
            "word_family": ["feel（动词，感觉；觉得，felt — felt）；feeling（名词，感觉）。"],
            "memory_tip": "牢记中考高频结构 `feel like doing sth` = `want to do sth`。",
        },
        {
            "term": "so ... that ...",
            "ipa": "/səʊ ... ðæt/",
            "stars": 5,
            "section": "Section B Part 2",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定句型 pattern",
                    "senses": [
                        {
                            "en": "used to say that something happens because of the high degree of a quality",
                            "zh": "如此……以至于……",
                            "ex_en": "The scenery was so beautiful that we stopped to take photos.",
                            "ex_zh": "风景如此美丽，以至于我们停下来拍照。",
                        }
                    ],
                    "notes": ["结构为 `so + 形容词/副词 + that 从句`，注意与 `such + (a/an) + 形容词 + 名词 + that 从句` 区分。"],
                }
            ],
            "phrases": [
                ("so ... that ...", "如此……以至于……", "He was so tired that he fell asleep soon.", "他如此累，以至于很快就睡着了。"),
            ],
            "word_family": ["同类句型对比：`such ... that ...`（后接名词短语）、`too ... to ...`（太……而不能……）。"],
            "memory_tip": "记住“so 形副，such 名”：so 后面紧跟形容词或副词。",
        },
        {
            "term": "be proud of",
            "ipa": "/biː praʊd ɒv/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "to feel pleased and satisfied about someone or something",
                            "zh": "为……感到骄傲/自豪",
                            "ex_en": "We are proud of our country's history.",
                            "ex_zh": "我们为国家的历史感到自豪。",
                        }
                    ],
                    "notes": ["同义短语为 `take pride in`，of 后接名词、代词或动名词。"],
                }
            ],
            "phrases": [
                ("be proud of", "为……感到骄傲", "Her parents are proud of her progress.", "她的父母为她的进步感到骄傲。"),
            ],
            "word_family": ["proud（形容词，骄傲的）；pride（名词，自豪；骄傲）。"],
            "memory_tip": "be proud of = take pride in，注意介词搭配分别为 of 和 in。",
        },
        {
            "term": "along the way",
            "ipa": "/əˈlɒŋ ðə weɪ/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "during a journey or while something is happening",
                            "zh": "沿途；一路上；在过程中",
                            "ex_en": "We met many friendly people along the way.",
                            "ex_zh": "我们一路上遇到了许多友好的人。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("along the way", "沿途；一路上", "They took many photos along the way.", "他们一路上拍了许多照片。"),
            ],
            "word_family": ["way（名词，路；方式）；on the way（在路上）；by the way（顺便说一下）。"],
            "memory_tip": "along（沿着）+ the way（路）→ 沿途；一路上。",
        },
        {
            "term": "learn about",
            "ipa": "/lɜːn əˈbaʊt/",
            "stars": 5,
            "section": "Section B Part 1",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "短语动词 phrasal verb",
                    "senses": [
                        {
                            "en": "to get knowledge or information about something",
                            "zh": "了解关于……",
                            "ex_en": "We visited the museum to learn about Russian history.",
                            "ex_zh": "我们参观了博物馆以了解俄罗斯历史。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("learn about", "了解关于……", "Students can learn about ancient art in this class.", "学生可以在这门课上了解古代艺术。"),
            ],
            "word_family": ["learn（动词，学习，learnt/learned）；learn from（向……学习）。"],
            "memory_tip": "learn about 侧重“了解某方面情况”，learn from 侧重“向某人或某事学习”。",
        },
    ],
    2: [
        {
            "term": "chore",
            "ipa": "/tʃɔː(r)/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a routine job around the house, such as cleaning or washing",
                            "zh": "家务；杂务；日常琐事",
                            "ex_en": "I help my parents do chores every weekend.",
                            "ex_zh": "我每个周末都帮父母做家务。",
                        }
                    ],
                    "countability": "可数；chore → chores，常用复数形式 chores",
                }
            ],
            "phrases": [
                ("do chores", "做家务", "Children can learn life skills by doing chores.", "孩子们可以通过做家务学习生活技能。"),
                ("household chores", "家务活", "We share the household chores in our family.", "我们家共同分担家务活。"),
            ],
            "word_family": ["housework（不可数名词，家务劳动）。"],
            "memory_tip": "chore 是可数名词，常以复数 do chores 出现；注意对比不可数名词 housework。",
        },
        {
            "term": "softly",
            "ipa": "/ˈsɒftli/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "副词 adverb",
                    "senses": [
                        {
                            "en": "quietly, gently, or in a low voice",
                            "zh": "轻柔地；温柔地；轻轻地",
                            "ex_en": "She spoke softly so as not to wake the baby.",
                            "ex_zh": "她轻声说话，以免吵醒宝宝。",
                        }
                    ],
                    "comparison": "more softly；most softly",
                    "antonyms": "loudly（大声地）；hard（猛烈地）",
                }
            ],
            "phrases": [
                ("speak softly", "轻声说话", "Please speak softly in the library.", "请在图书馆轻声说话。"),
            ],
            "word_family": ["soft（形容词，柔软的；轻柔的）；softness（名词，柔和）。"],
            "memory_tip": "soft（轻柔的）直接加 -ly 变成副词 softly。",
        },
        {
            "term": "afraid",
            "ipa": "/əˈfreɪd/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "feeling fear or worried that something bad may happen",
                            "zh": "担心的；害怕的",
                            "ex_en": "Don't be afraid to ask questions in class.",
                            "ex_zh": "在课堂上不要害怕提问。",
                        }
                    ],
                    "comparison": "more afraid；most afraid；通常只作表语，不直接放在名词前",
                    "antonyms": "brave（勇敢的）",
                }
            ],
            "phrases": [
                ("be afraid of sth/doing sth", "害怕某物/担心发生某事", "The little boy is afraid of the dark.", "这个小男孩怕黑。"),
                ("be afraid to do sth", "不敢做某事", "She was afraid to speak in front of the class.", "她不敢在全班面前讲话。"),
                ("I'm afraid so", "恐怕是的", "Will it rain tomorrow? — I'm afraid so.", "明天会下雨吗？——恐怕是的。"),
            ],
            "word_family": ["fear（名词/动词，害怕）；frightened（形容词，受惊吓的）。"],
            "memory_tip": "afraid 是表语形容词，考点集中在 `be afraid of (doing)` 与 `be afraid to do`。",
        },
        {
            "term": "sell",
            "ipa": "/sel/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to give something to someone in exchange for money",
                            "zh": "卖；出售",
                            "ex_en": "They decided to sell their old house.",
                            "ex_zh": "他们决定卖掉旧房子。",
                        }
                    ],
                    "verb_type": "及物/不及物动词；sell sb sth / sell sth to sb",
                    "forms": "sell — sold — sold，不规则变化",
                }
            ],
            "phrases": [
                ("sell out", "卖完；售罄", "The concert tickets sold out in an hour.", "音乐会门票在一小时内就卖光了。"),
                ("for sale", "待售；出售中", "There is a sign saying 'House for Sale'.", "外面挂着“房屋出售”的牌子。"),
            ],
            "word_family": ["sale（名词，出售；销售）；seller（名词，卖家）；buy（反义词，买）。"],
            "memory_tip": "不规则变化 sell — sold — sold，可与 tell — told — told 成对记忆。",
        },
        {
            "term": "heavy",
            "ipa": "/ˈhevi/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "weighing a lot; hard to lift or carry",
                            "zh": "沉重的；繁重的",
                            "ex_en": "He helped Grandpa carry the heavy luggage.",
                            "ex_zh": "他帮爷爷拎沉重的行李。",
                        },
                        {
                            "en": "great in amount or force, such as rain or traffic",
                            "zh": "（雨、雪、交通等）大的；猛烈的",
                            "ex_en": "There was heavy rain yesterday afternoon.",
                            "ex_zh": "昨天下午下了大雨。",
                        },
                    ],
                    "comparison": "heavier；heaviest",
                    "antonyms": "light（轻的；微小的）",
                }
            ],
            "phrases": [
                ("heavy rain", "大雨", "We stayed at home because of the heavy rain.", "因为下大雨，我们待在家里。"),
                ("heavy traffic", "交通拥挤", "The heavy traffic made us ten minutes late.", "拥堵的交通使我们迟到了十分钟。"),
            ],
            "word_family": ["heavily（副词，猛烈地；沉重地）；weight（名词，重量）。"],
            "memory_tip": "以辅音字母加 y 结尾：heavy → heavier → heaviest（变 y 为 i 加 -er/-est），副词 heavily。",
        },
        {
            "term": "foolish",
            "ipa": "/ˈfuːlɪʃ/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "silly; not showing good sense or judgement",
                            "zh": "愚蠢的；傻的",
                            "ex_en": "It was foolish of him to give up so easily.",
                            "ex_zh": "他这么轻易放弃真是太愚蠢了。",
                        }
                    ],
                    "comparison": "more foolish；most foolish",
                    "antonyms": "wise（明智的）；clever（聪明的）",
                }
            ],
            "phrases": [
                ("make a foolish mistake", "犯蠢错", "Try not to make such a foolish mistake again.", "尽量别再犯这样愚蠢的错误。"),
            ],
            "word_family": ["fool（名词/动词，傻瓜；愚弄）；silly（近义词，愚蠢的）。"],
            "memory_tip": "fool（傻瓜）+ -ish（……的）→ 愚蠢的；常用于 `It is foolish of sb to do sth`。",
        },
        {
            "term": "neighbour",
            "ipa": "/ˈneɪbə(r)/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a person who lives next to you or near you",
                            "zh": "邻居",
                            "ex_en": "Our new neighbour brought us some fresh biscuits.",
                            "ex_zh": "我们的新邻居给我们送来了一些新鲜饼干。",
                        }
                    ],
                    "countability": "可数；neighbour → neighbours",
                }
            ],
            "phrases": [
                ("next-door neighbour", "隔壁邻居", "My next-door neighbour is very kind.", "我的隔壁邻居非常善良。"),
            ],
            "word_family": ["neighbourhood（名词，街区；社区）。"],
            "memory_tip": "英式拼写 neighbour（含 u），美式拼写 neighbor。",
            "notes": ["英式常用 neighbour，美式常用 neighbor。"],
        },
        {
            "term": "fill",
            "ipa": "/fɪl/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to make something full, or to become full",
                            "zh": "填满；填充；装满",
                            "ex_en": "Please fill the bottle with warm water.",
                            "ex_zh": "请把瓶子装满温水。",
                        }
                    ],
                    "verb_type": "及物/不及物动词；fill sth with sth",
                    "forms": "fill — filled — filled，规则变化",
                }
            ],
            "phrases": [
                ("fill sth with sth", "用某物装满某物", "He filled his bag with books.", "他把书包里装满了书。"),
                ("be filled with", "充满……", "The room was filled with laughter.", "房间里充满了笑声。"),
                ("fill out / fill in", "填写（表格）", "Please fill in this form carefully.", "请仔细填写这张表格。"),
            ],
            "word_family": ["full（形容词，满的）；be full of = be filled with（充满）。"],
            "memory_tip": "动词 fill（装满）配介词 with，形容词 full（满的）配介词 of。",
        },
        # Standalone exam phrases for Unit 2
        {
            "term": "be familiar with",
            "ipa": "/biː fəˈmɪliə(r) wɪð/",
            "stars": 4,
            "section": "Section B Part 1",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "to know something or someone well",
                            "zh": "对……熟悉",
                            "ex_en": "Are you familiar with this neighbourhood?",
                            "ex_zh": "你对这个街区熟悉吗？",
                        }
                    ],
                    "notes": ["注意区分：`人 + be familiar with + 物`（某人熟悉某物）与 `物 + be familiar to + 人`（某物为某人所熟悉）。"],
                }
            ],
            "phrases": [
                ("be familiar with", "对……熟悉", "She is familiar with the local customs.", "她熟悉当地的风俗。"),
            ],
            "word_family": ["familiar（形容词，熟悉的）；unfamiliar（反义词，不熟悉的）。"],
            "memory_tip": "人做主语用 with，物做主语用 to。",
        },
        {
            "term": "leave sb alone",
            "ipa": "/liːv ˈsʌmbədi əˈləʊn/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "to stop bothering or talking to someone, or leave someone by themselves",
                            "zh": "不打扰某人；留下某人独自一人",
                            "ex_en": "Please leave me alone for a few minutes.",
                            "ex_zh": "请让我独自待几分钟。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("leave sb alone", "不打扰某人；丢下某人", "Leave the sleeping dog alone.", "别去打扰那只正在睡觉的狗。"),
            ],
            "word_family": ["leave（动词，离开；留下，left — left）；alone（副词/形容词，独自）。"],
            "memory_tip": "leave sb alone 表示“让某人独自待着 / 别打扰某人”。",
        },
        {
            "term": "before long",
            "ipa": "/bɪˈfɔː(r) lɒŋ/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "soon; after a short time",
                            "zh": "不久之后；很快",
                            "ex_en": "Before long, the whole family moved into the new apartment.",
                            "ex_zh": "不久之后，全家人都搬进了新公寓。",
                        }
                    ],
                    "notes": ["对比：`before long`（不久以后）vs `long before`（很久以前）。"],
                }
            ],
            "phrases": [
                ("before long", "不久之后", "It began to snow before long.", "不久之后就开始下雪了。"),
            ],
            "word_family": ["long before（很久以前）；not long after（不久之后）。"],
            "memory_tip": "before long 中心词在 soon/很快（没过多久），long before 中心词在 before（很久以前）。",
        },
    ],
    3: [
        {
            "term": "most",
            "ipa": "/məʊst/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 副词 adverb",
                    "senses": [
                        {
                            "en": "to the greatest degree; used to form the superlative",
                            "zh": "最；非常；最多",
                            "ex_en": "What subject do you like most?",
                            "ex_zh": "你最喜欢哪个科目？",
                        }
                    ],
                },
                {
                    "heading": "2. 限定词/代词 determiner & pronoun",
                    "senses": [
                        {
                            "en": "nearly all; the largest number or amount",
                            "zh": "大多数；大部分",
                            "ex_en": "Most students walk or ride bikes to school.",
                            "ex_zh": "大多数学生步行或骑车上学。",
                        }
                    ],
                },
            ],
            "phrases": [
                ("most of", "……中的大多数", "Most of my classmates enjoy reading.", "我的大多数同学都喜欢阅读。"),
                ("at most", "至多；不超过", "The walk takes ten minutes at most.", "步行最多需要十分钟。"),
                ("make the most of", "充分利用", "We should make the most of our spare time.", "我们应该充分利用空闲时间。"),
            ],
            "word_family": ["much/many → more → most；mostly（副词，主要地；多半）。"],
            "memory_tip": "记住 `most of + the/物主代词 + 名词`，不加冠词时直接说 `most + 复数名词`。",
        },
        {
            "term": "efficiently",
            "ipa": "/ɪˈfɪʃntli/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "副词 adverb",
                    "senses": [
                        {
                            "en": "in a well-organized way without wasting time or energy",
                            "zh": "效率高地；有效地",
                            "ex_en": "Making a study plan helps us learn more efficiently.",
                            "ex_zh": "制定学习计划有助于我们更高效地学习。",
                        }
                    ],
                    "comparison": "more efficiently；most efficiently",
                    "antonyms": "inefficiently（低效地）",
                }
            ],
            "phrases": [
                ("work efficiently", "高效工作", "Good tools help workers work efficiently.", "好工具能帮助工人高效工作。"),
            ],
            "word_family": ["efficient（形容词，高效的）；efficiency（名词，效率）。"],
            "memory_tip": "efficient（高效的）加 -ly 变为副词 efficiently，修饰动词。",
        },
        {
            "term": "treat",
            "ipa": "/triːt/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 动词 verb",
                    "senses": [
                        {
                            "en": "to behave towards someone or deal with something in a particular way",
                            "zh": "对待；看待；处理",
                            "ex_en": "We should treat everyone with kindness and respect.",
                            "ex_zh": "我们应该以善意和尊重对待每一个人。",
                        },
                        {
                            "en": "to give medical care to a person or illness",
                            "zh": "治疗；医治",
                            "ex_en": "Doctors use new medicine to treat the disease.",
                            "ex_zh": "医生们用新药治疗这种疾病。",
                        },
                    ],
                    "verb_type": "及物动词；treat sb with / treat sb as",
                    "forms": "treat — treated — treated，规则变化",
                },
                {
                    "heading": "2. 名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "something special and enjoyable you give someone or pay for",
                            "zh": "款待；乐事",
                            "ex_en": "Ice cream on a hot day is a real treat.",
                            "ex_zh": "大热天吃冰淇淋真是一大享受。",
                        }
                    ],
                    "countability": "可数；treat → treats",
                },
            ],
            "phrases": [
                ("treat sb as", "把某人当作……看待", "She treats the dog as a member of her family.", "她把这只狗当作家人一样看待。"),
                ("treat sb with", "以……态度对待某人", "Always treat others with politeness.", "始终要礼貌待人。"),
            ],
            "word_family": ["treatment（名词，对待；治疗）。"],
            "memory_tip": "重点记忆两个高频搭配：`treat sb as ...`（把某人当作）与 `treat sb to ...`（请某人吃/看）。",
        },
        {
            "term": "notice",
            "ipa": "/ˈnəʊtɪs/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 动词 verb",
                    "senses": [
                        {
                            "en": "to see, hear, or become aware of someone or something",
                            "zh": "注意到；察觉",
                            "ex_en": "Did you notice the sign on the wall?",
                            "ex_zh": "你注意到墙上的告示了吗？",
                        }
                    ],
                    "verb_type": "及物动词；notice sb do/doing sth",
                    "forms": "notice — noticed — noticed，规则变化",
                },
                {
                    "heading": "2. 名词 noun（可数/不可数名词）",
                    "senses": [
                        {
                            "en": "a written sign giving information; attention",
                            "zh": "通知；布告；注意",
                            "ex_en": "There is a notice about the sports meeting at the gate.",
                            "ex_zh": "大门口有一张关于运动会的通知。",
                        }
                    ],
                    "countability": "作“通知/告示”可数：notice → notices；作“注意”不可数",
                },
            ],
            "phrases": [
                ("notice sb doing sth", "注意到某人正在做某事", "I noticed a boy reading under the tree.", "我注意到一个男孩正在树下读书。"),
                ("take notice of", "注意；留意", "Take notice of the traffic lights when crossing the street.", "过马路时要注意交通信号灯。"),
            ],
            "word_family": ["note（名词/动词，笔记；注意）；noticeable（形容词，显而易见的）。"],
            "memory_tip": "notice 是感官动词，中考常考 `notice sb do sth`（全过程）与 `notice sb doing sth`（正在进行）。",
        },
        {
            "term": "above",
            "ipa": "/əˈbʌv/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 介词 preposition",
                    "senses": [
                        {
                            "en": "in or to a higher position than something else",
                            "zh": "在……上面；高于",
                            "ex_en": "The plane flew above the clouds.",
                            "ex_zh": "飞机在云层上方飞行。",
                        }
                    ],
                },
                {
                    "heading": "2. 副词 adverb",
                    "senses": [
                        {
                            "en": "in a higher place or earlier in a piece of writing",
                            "zh": "在上面；以上",
                            "ex_en": "See the example above.",
                            "ex_zh": "参见上面的例子。",
                        }
                    ],
                },
            ],
            "phrases": [
                ("above all", "最重要的是；首先", "Above all, stay safe and keep calm.", "最重要的是，保持安全与冷静。"),
            ],
            "word_family": ["below（反义词，在……下面）；over（近义对比，正上方）。"],
            "memory_tip": "above 指位置高于（不一定在正上方，不接触），反义词是 below；on 指接触表面。",
        },
        {
            "term": "soft",
            "ipa": "/sɒft/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "not hard or firm; pleasant and gentle to touch or hear",
                            "zh": "软的；柔软的；轻柔的",
                            "ex_en": "The sweater feels very soft and warm.",
                            "ex_zh": "这件毛衣摸起来很柔软、暖和。",
                        }
                    ],
                    "comparison": "softer；softest",
                    "antonyms": "hard（硬的）；loud（响亮的）",
                }
            ],
            "phrases": [
                ("soft drink", "软饮料（不含酒精饮料）", "Children should not drink too many soft drinks.", "孩子们不应该喝太多软饮料。"),
            ],
            "word_family": ["softly（副词，轻柔地）；soften（动词，使变软）。"],
            "memory_tip": "soft 对 hard（硬的），还可记 soft music（轻音乐）、soft drink（软饮料）。",
        },
        {
            "term": "dragon",
            "ipa": "/ˈdræɡən/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a large imaginary animal with wings and a long tail that can breathe fire",
                            "zh": "龙",
                            "ex_en": "The dragon is an important symbol in Chinese culture.",
                            "ex_zh": "龙是中国文化中的重要象征。",
                        }
                    ],
                    "countability": "可数；dragon → dragons",
                }
            ],
            "phrases": [
                ("Dragon Boat Festival", "端午节", "We eat zongzi at the Dragon Boat Festival.", "我们在端午节吃粽子。"),
                ("dragon dance", "舞龙", "People performed a dragon dance in the street.", "人们在街上表演了舞龙。"),
            ],
            "word_family": ["dragonfly（名词，蜻蜓）。"],
            "memory_tip": "结合文化节日 Dragon Boat Festival（端午节）记忆。",
        },
        {
            "term": "princess",
            "ipa": "/ˌprɪnˈses/",
            "stars": 3,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a female member of a royal family, especially the daughter of a king or queen",
                            "zh": "公主",
                            "ex_en": "In the story, the princess saved the kingdom.",
                            "ex_zh": "在故事里，公主拯救了王国。",
                        }
                    ],
                    "countability": "可数；princess → princesses",
                }
            ],
            "phrases": [
                ("a fairy-tale princess", "童话故事里的公主", "She played the role of a princess in the school play.", "她在校园剧里扮演公主。"),
            ],
            "word_family": ["prince（名词，王子）；queen（名词，王后/女王）；king（名词，国王）。"],
            "memory_tip": "prince（王子）去 e 加 -ess（女性后缀）→ princess（公主）。",
        },
        {
            "term": "hurt",
            "ipa": "/hɜːt/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to cause physical pain or emotional sadness; to feel pain",
                            "zh": "（使）受伤；疼痛；伤害",
                            "ex_en": "Be careful not to hurt yourself when climbing.",
                            "ex_zh": "攀爬时小心别伤到自己。",
                        }
                    ],
                    "verb_type": "及物/不及物动词",
                    "forms": "hurt — hurt — hurt，不规则变化（AAA 型）",
                }
            ],
            "phrases": [
                ("hurt oneself", "伤着自己", "He fell off his bike and hurt himself.", "他从自行车上摔下来伤到了自己。"),
                ("get hurt", "受伤", "Wear a helmet so you won't get hurt.", "戴上头盔，这样才不会受伤。"),
            ],
            "word_family": ["hurtful（形容词，伤人的）。"],
            "memory_tip": "hurt 三态同形（hurt — hurt — hurt），常见 `get hurt` 与 `hurt oneself`。",
        },
        {
            "term": "free",
            "ipa": "/friː/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 动词 verb",
                    "senses": [
                        {
                            "en": "to allow someone or something to leave a place where they were kept; to remove trouble",
                            "zh": "解除；使摆脱；释放",
                            "ex_en": "They freed the bird from the cage.",
                            "ex_zh": "他们把鸟从笼子里放了出来。",
                        }
                    ],
                    "verb_type": "及物动词；free sb/sth from",
                    "forms": "free — freed — freed，规则变化",
                },
                {
                    "heading": "2. 形容词 adjective",
                    "senses": [
                        {
                            "en": "not busy; costing nothing; able to do what you want",
                            "zh": "空闲的；免费的；自由的",
                            "ex_en": "The museum is free for students.",
                            "ex_zh": "这家博物馆对学生免费。",
                        }
                    ],
                    "comparison": "freer；freest",
                    "antonyms": "busy（忙碌的）",
                },
            ],
            "phrases": [
                ("in one's free time", "在某人空闲时间", "I like painting in my free time.", "我喜欢在空闲时间画画。"),
                ("feel free to do sth", "尽管/随意做某事", "Feel free to ask me if you have any questions.", "如果有任何问题，请随时问我。"),
                ("for free", "免费地", "You can download the guide for free.", "你可以免费下载这份指南。"),
            ],
            "word_family": ["freely（副词，自由地）；freedom（名词，自由）。"],
            "memory_tip": "free 作形容词有“空闲/免费/自由”三层常用义，作动词意为“释放/解除”。",
        },
        {
            "term": "fall",
            "ipa": "/fɔːl/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "the act of dropping down from a higher place; autumn (AmE)",
                            "zh": "下落；跌落；秋天（美式）",
                            "ex_en": "He had a bad fall on the icy road.",
                            "ex_zh": "他在结冰的路上重重摔了一跤。",
                        }
                    ],
                    "countability": "可数；fall → falls",
                },
                {
                    "heading": "2. 动词 verb",
                    "senses": [
                        {
                            "en": "to drop down quickly towards the ground; to become",
                            "zh": "落下；跌倒；变成（系动词）",
                            "ex_en": "Leaves fall from the trees in autumn.",
                            "ex_zh": "秋天树叶从树上落下来。",
                        }
                    ],
                    "verb_type": "不及物动词 / 系动词（如 fall asleep）",
                    "forms": "fall — fell — fallen，不规则变化",
                },
            ],
            "phrases": [
                ("fall asleep", "入睡", "He was so tired that he fell asleep at once.", "他太累了，立刻就睡着了。"),
                ("fall down", "跌倒；倒塌", "Be careful not to fall down on the wet floor.", "小心别在湿滑的地板上摔倒。"),
                ("fall behind", "落后", "Keep working hard so you won't fall behind.", "继续努力，这样你就不会落后。"),
            ],
            "word_family": ["fallen（过去分词/形容词，落下的）；autumn（英式，秋天）。"],
            "memory_tip": "重点区分两组三态：`fall — fell — fallen`（落下）与 `feel — felt — felt`（感觉）。",
        },
        {
            "term": "safely",
            "ipa": "/ˈseɪfli/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "副词 adverb",
                    "senses": [
                        {
                            "en": "without being hurt or damaged",
                            "zh": "安全地",
                            "ex_en": "The plane landed safely at the airport.",
                            "ex_zh": "飞机安全降落在机场。",
                        }
                    ],
                    "comparison": "more safely；most safely",
                    "antonyms": "dangerously（危险地）",
                }
            ],
            "phrases": [
                ("arrive safely", "安全到达", "Let me know when you arrive safely.", "你安全到达后告诉我一声。"),
            ],
            "word_family": ["safe（形容词，安全的）；safety（名词，安全）；save（动词，拯救；节约）。"],
            "memory_tip": "safe 加 -ly 变副词 safely（不去掉 e）；加 -ty 变名词 safety。",
        },
        {
            "term": "instead",
            "ipa": "/ɪnˈsted/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "副词 adverb",
                    "senses": [
                        {
                            "en": "in place of someone or something else",
                            "zh": "反而；代替",
                            "ex_en": "We didn't go out; we stayed at home and read instead.",
                            "ex_zh": "我们没有出去，而是待在家里看书。",
                        }
                    ],
                    "notes": ["instead 单独位于句首或句末；接名词/动名词时必须用 `instead of`。"],
                }
            ],
            "phrases": [
                ("instead of", "代替；而不是", "Let's walk to school instead of taking a bus.", "我们步行去上学，而不是坐公交车吧。"),
            ],
            "word_family": ["instead（副词）；instead of（介词短语，后接名词或 doing）。"],
            "memory_tip": "记住考点口诀：句尾独立用 `instead`，中间连接接宾语用 `instead of`。",
        },
        {
            "term": "kingdom",
            "ipa": "/ˈkɪŋdəm/",
            "stars": 3,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a country ruled by a king or a queen",
                            "zh": "王国",
                            "ex_en": "The wise king ruled a peaceful kingdom.",
                            "ex_zh": "那位明智的国王统治着一个和平的王国。",
                        }
                    ],
                    "countability": "可数；kingdom → kingdoms",
                }
            ],
            "phrases": [
                ("the United Kingdom", "联合王国（英国）", "London is the capital of the United Kingdom.", "伦敦是英国的首都。"),
            ],
            "word_family": ["king（名词，国王）+ -dom（表示领域、状态，如 freedom）。"],
            "memory_tip": "king（国王）+ -dom（领地）→ 国王统治的地方，即“王国”。",
        },
        {
            "term": "pleased",
            "ipa": "/pliːzd/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "happy or satisfied about something",
                            "zh": "高兴的；满意的",
                            "ex_en": "The teacher was pleased with our teamwork.",
                            "ex_zh": "老师对我们的团队合作感到满意。",
                        }
                    ],
                    "comparison": "more pleased；most pleased",
                    "antonyms": "disappointed（失望的）；angry（生气的）",
                }
            ],
            "phrases": [
                ("be pleased with", "对……感到满意", "My parents are pleased with my exam results.", "我的父母对我的考试成绩很满意。"),
                ("be pleased to do sth", "高兴地做某事", "I am pleased to help you with your English.", "我很高兴帮你学英语。"),
            ],
            "word_family": ["please（动词/感叹词，使高兴；请）；pleasant（形容词，令人愉快的）；pleasure（名词，愉快）。"],
            "memory_tip": "pleased 修饰人（感到高兴/满意的），pleasant 修饰事物或天气（令人愉快的）。",
        },
        {
            "term": "save",
            "ipa": "/seɪv/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to rescue someone or something from danger or harm",
                            "zh": "救；救助",
                            "ex_en": "The firemen arrived quickly and saved the boy.",
                            "ex_zh": "消防员迅速赶到，救出了那个男孩。",
                        },
                        {
                            "en": "to keep money, time, or energy instead of wasting it",
                            "zh": "节约；节省；储存",
                            "ex_en": "Taking the subway can save a lot of time.",
                            "ex_zh": "坐地铁能节省很多时间。",
                        },
                    ],
                    "verb_type": "及物动词；save sb/sth from",
                    "forms": "save — saved — saved，规则变化",
                }
            ],
            "phrases": [
                ("save a lot of time", "节约许多时间", "Smart tools help people save a lot of time.", "智能工具帮助人们节约很多时间。"),
                ("save water / money", "节约用水/攒钱", "We should turn off the tap to save water.", "我们应该关紧水龙头以节约用水。"),
                ("save one's life", "挽救某人的生命", "The doctor worked hard to save the patient's life.", "医生努力挽救病人的生命。"),
            ],
            "word_family": ["safe（形容词，安全的）；safety（名词，安全）。"],
            "memory_tip": "save 在阅读和写作中三大高频义：救（人）、省（钱/时间/水电）、保存（文件）。",
        },
        {
            "term": "solution",
            "ipa": "/səˈluːʃn/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a way of solving a problem or dealing with a difficult situation",
                            "zh": "解决办法；答案",
                            "ex_en": "We found a good solution to the traffic problem.",
                            "ex_zh": "我们找到了解决交通问题的好办法。",
                        }
                    ],
                    "countability": "可数；solution → solutions",
                }
            ],
            "phrases": [
                ("a solution to ...", "……的解决办法", "Communication is often the best solution to a misunderstanding.", "沟通往往是化解误解的最佳办法。"),
            ],
            "word_family": ["solve（动词，解决）。"],
            "memory_tip": "注意核心介词搭配：`the solution to the problem`（类似 the key to / the answer to）。",
        },
        # Standalone exam phrases for Unit 3
        {
            "term": "be different from",
            "ipa": "/biː ˈdɪfrənt frɒm/",
            "stars": 5,
            "section": "Section A Part 2",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "not the same as someone or something else",
                            "zh": "与……不同",
                            "ex_en": "My hobby is different from my brother's.",
                            "ex_zh": "我的爱好和我哥哥的不同。",
                        }
                    ],
                    "notes": ["反义表达为 `be the same as`（与……相同）或 `be similar to`（与……相似）。"],
                }
            ],
            "phrases": [
                ("be different from", "与……不同", "Life in the city is different from life in the countryside.", "城市生活与乡村生活不同。"),
            ],
            "word_family": ["different（形容词，不同的）；difference（名词，差异）。"],
            "memory_tip": "成组记忆：`be different from`（不同）、`be similar to`（相似）、`be the same as`（相同）。",
        },
        {
            "term": "benefit from",
            "ipa": "/ˈbenɪfɪt frɒm/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "to get help, advantage, or improvement from something",
                            "zh": "从……中受益",
                            "ex_en": "Students benefit a lot from daily reading.",
                            "ex_zh": "学生从每天阅读中受益良多。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("benefit from", "受益于；从……获益", "Everyone can benefit from good communication skills.", "每个人都能从良好的沟通技巧中获益。"),
            ],
            "word_family": ["benefit（动词/名词，受益；益处）；beneficial（形容词，有益的）。"],
            "memory_tip": "benefit 作动词表示“从……受益”时，固定接介词 from。",
        },
        {
            "term": "in no time",
            "ipa": "/ɪn nəʊ taɪm/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "very quickly; almost immediately",
                            "zh": "很快；立刻",
                            "ex_en": "With everyone's help, the room was clean in no time.",
                            "ex_zh": "在大家的帮助下，房间很快就被打扫干净了。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("in no time", "很快；转眼之间", "They solved the problem in no time.", "他们很快就解决了这个问题。"),
            ],
            "word_family": ["at no time（绝不）；on time（按时）；in time（及时）。"],
            "memory_tip": "字面“不需要任何时间”，即“很快；立刻”。",
        },
    ],
    4: [
        {
            "term": "large",
            "ipa": "/lɑːdʒ/",
            "stars": 5,
            "section": "Section A Part 1",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "big in size, amount, or number",
                            "zh": "大的；大量的",
                            "ex_en": "The blue whale is the largest animal on earth.",
                            "ex_zh": "蓝鲸是地球上最大的动物。",
                        }
                    ],
                    "comparison": "larger；largest",
                    "antonyms": "small（小的）；tiny（极小的）",
                }
            ],
            "phrases": [
                ("a large number of", "大量的（接复数名词）", "A large number of tourists visit the park in autumn.", "秋天有大量游客参观这座公园。"),
                ("large amounts of", "大量的（接不可数名词）", "Bamboo forests hold large amounts of water.", "竹林储存着大量的水。"),
            ],
            "word_family": ["largely（副词，主要地）；enlarge（动词，扩大）。"],
            "memory_tip": "描述人口多少常用 `a large/small population`，不用 many/few。",
        },
        {
            "term": "climb",
            "ipa": "/klaɪm/",
            "stars": 5,
            "section": "Section A Part 1",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to move up, down, or across something using your hands and feet",
                            "zh": "攀爬；爬",
                            "ex_en": "Cats can climb trees very quickly.",
                            "ex_zh": "猫能很快地爬上树。",
                        }
                    ],
                    "verb_type": "及物/不及物动词；climb up / climb the mountain",
                    "forms": "climb — climbed — climbed，规则变化",
                }
            ],
            "phrases": [
                ("climb the mountain", "爬山", "We decided to climb the mountain early in the morning.", "我们决定清晨去爬山。"),
                ("climb up", "向上爬", "The monkey climbed up the tall tree.", "猴子爬上了高高的树。"),
            ],
            "word_family": ["climber（名词，登山者；攀爬植物）。"],
            "memory_tip": "注意发音：词尾字母 b 不发音（/klaɪm/）。",
        },
        {
            "term": "blow",
            "ipa": "/bləʊ/",
            "stars": 5,
            "section": "Section A Part 1",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to move as air or wind; to send air out of your mouth",
                            "zh": "吹；刮（风）",
                            "ex_en": "A cool wind began to blow from the sea.",
                            "ex_zh": "一阵凉风开始从海上吹来。",
                        }
                    ],
                    "verb_type": "及物/不及物动词",
                    "forms": "blow — blew — blown，不规则变化",
                }
            ],
            "phrases": [
                ("blow out", "吹灭（蜡烛等）", "Make a wish before you blow out the candles.", "吹灭蜡烛前许个愿。"),
                ("blow away", "吹走", "The strong wind blew my hat away.", "大风把我的帽子吹走了。"),
            ],
            "word_family": ["blow — blew — blown（类似 grow — grew — grown、know — knew — known）。"],
            "memory_tip": "ow 结尾不规则动词同组记：`blow — blew — blown`。",
        },
        {
            "term": "whale",
            "ipa": "/weɪl/",
            "stars": 4,
            "section": "Section A Part 1",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a very large sea animal that breathes air through a hole at the top of its head",
                            "zh": "鲸鱼",
                            "ex_en": "The blue whale is the heaviest animal in the ocean.",
                            "ex_zh": "蓝鲸是海洋中最重的动物。",
                        }
                    ],
                    "countability": "可数；whale → whales",
                }
            ],
            "phrases": [
                ("blue whale", "蓝鲸", "People like watching blue whales swim in the sea.", "人们喜欢看蓝鲸在海里游泳。"),
            ],
            "word_family": ["blue whale（蓝鲸）；相关生物常识：鲸是哺乳动物（mammal），不是鱼。"],
            "memory_tip": "注意拼写：wh- 开头，与 wheel（车轮）区分。",
        },
        {
            "term": "subject",
            "ipa": "/ˈsʌbdʒɪkt/",
            "stars": 5,
            "section": "Section A Part 2",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "an area of knowledge that you study at school",
                            "zh": "科目；学科",
                            "ex_en": "English is my favourite school subject.",
                            "ex_zh": "英语是我最喜欢的学校科目。",
                        },
                        {
                            "en": "the thing or person that is being talked about, written about, or painted",
                            "zh": "主题；题材；主语",
                            "ex_en": "Bamboo is a popular subject in Chinese paintings.",
                            "ex_zh": "竹子是中国画中很受欢迎的主题。",
                        },
                    ],
                    "countability": "可数；subject → subjects",
                }
            ],
            "phrases": [
                ("favourite subject", "最喜欢的科目", "What is your favourite subject this term?", "这学期你最喜欢的科目是什么？"),
            ],
            "word_family": ["subject（主题；主语）vs object（宾语；物体）。"],
            "memory_tip": "在学校表“学科”，在写作/绘画中表“主题”，在语法中表“主语”。",
        },
        {
            "term": "drop",
            "ipa": "/drɒp/",
            "stars": 5,
            "section": "Section B Part 1",
            "pos": [
                {
                    "heading": "1. 动词 verb",
                    "senses": [
                        {
                            "en": "to fall or let something fall; to become lower",
                            "zh": "下降；滴落；掉下",
                            "ex_en": "The temperature will drop tonight.",
                            "ex_zh": "今晚气温将会下降。",
                        }
                    ],
                    "verb_type": "及物/不及物动词",
                    "forms": "drop — dropped — dropped，双写 p",
                },
                {
                    "heading": "2. 名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a very small amount of liquid; a fall in level or amount",
                            "zh": "滴；下降",
                            "ex_en": "A drop of rain fell on my nose.",
                            "ex_zh": "一滴雨落在了我的鼻子上。",
                        }
                    ],
                    "countability": "可数；drop → drops",
                },
            ],
            "phrases": [
                ("drop in", "顺便拜访", "Feel free to drop in at the weekend.", "周末有空随时来家里玩。"),
                ("drop sb a line", "给某人写信/发短信", "Drop me a line when you get to London.", "你到伦敦后给我写封信。"),
            ],
            "word_family": ["dropped / dropping（重读闭音节末尾双写 p）。"],
            "memory_tip": "词形规则：drop → dropped → dropping，记住双写 p；高频短语 `drop in`、`drop sb a line`。",
        },
        {
            "term": "last",
            "ipa": "/lɑːst/",
            "stars": 5,
            "section": "Section B Part 2",
            "pos": [
                {
                    "heading": "1. 动词 verb",
                    "senses": [
                        {
                            "en": "to continue for a particular length of time",
                            "zh": "持续；延续",
                            "ex_en": "The summer camp will last for two weeks.",
                            "ex_zh": "夏令营将持续两周。",
                        }
                    ],
                    "verb_type": "不及物动词；last (for) + 一段时间",
                    "forms": "last — lasted — lasted，规则变化",
                },
                {
                    "heading": "2. 限定词/形容词/副词 determiner, adjective & adverb",
                    "senses": [
                        {
                            "en": "coming after all others; most recent",
                            "zh": "最后的；上一个的",
                            "ex_en": "Last week we visited the science museum.",
                            "ex_zh": "上周我们参观了科学博物馆。",
                        }
                    ],
                    "antonyms": "first（第一的）",
                },
            ],
            "phrases": [
                ("last but not least", "最后但同样重要的", "Last but not least, remember to check your answers.", "最后但同样重要的是，记得检查答案。"),
                ("at last", "终于；最后", "At last, they reached the top of the hill.", "他们终于到达了山顶。"),
            ],
            "word_family": ["lasting（形容词，持久的）；lastly（副词，最后一点）。"],
            "memory_tip": "作动词“持续”时是不及物动词，不能用被动语态（如 `lasts two hours`）。",
        },
        {
            "term": "seem",
            "ipa": "/siːm/",
            "stars": 5,
            "section": "Section B Part 2",
            "pos": [
                {
                    "heading": "动词 verb（系动词）",
                    "senses": [
                        {
                            "en": "to appear to be or give the impression of being",
                            "zh": "看起来；似乎；好像",
                            "ex_en": "She seems very happy today.",
                            "ex_zh": "她今天看起来非常开心。",
                        }
                    ],
                    "verb_type": "系动词；接形容词、to do 或 that 从句",
                    "forms": "seem — seemed — seemed，规则变化",
                }
            ],
            "phrases": [
                ("seem to do sth", "似乎做某事", "He seems to know the answer.", "他似乎知道答案。"),
                ("It seems that ...", "似乎……；看起来……", "It seems that everyone enjoys the trip.", "看来大家都很喜欢这次旅行。"),
            ],
            "word_family": ["seemingly（副词，表面上；似乎）。"],
            "memory_tip": "三大高频句型：`seem + adj`、`seem to do`、`It seems that ...`。",
        },
        {
            "term": "size",
            "ipa": "/saɪz/",
            "stars": 5,
            "section": "Section B Part 2",
            "pos": [
                {
                    "heading": "名词 noun（可数/不可数名词）",
                    "senses": [
                        {
                            "en": "how big or small something is",
                            "zh": "大小；尺码；尺寸",
                            "ex_en": "What size shoes do you wear?",
                            "ex_zh": "你穿多大码的鞋？",
                        }
                    ],
                    "countability": "可数或不可数；size → sizes",
                }
            ],
            "phrases": [
                ("the size of", "……的大小", "An elephant's ear is huge in size.", "大象的耳朵尺寸很大。"),
                ("in size", "在尺寸上", "These two boxes are similar in size.", "这两个盒子大小相近。"),
            ],
            "word_family": ["large-sized（大号的）；medium-sized（中等大小的）。"],
            "memory_tip": "问尺码用 `What size ...?`，作比较用 `similar in size`。",
        },
        {
            "term": "cute",
            "ipa": "/kjuːt/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "attractive and pleasant, especially of animals or young children",
                            "zh": "可爱的；讨人喜欢的",
                            "ex_en": "The baby panda looks very cute.",
                            "ex_zh": "熊猫宝宝看起来非常可爱。",
                        }
                    ],
                    "comparison": "cuter；cutest",
                    "antonyms": "ugly（丑陋的）",
                }
            ],
            "phrases": [
                ("look cute", "看起来可爱", "The puppy looks cute in the photo.", "照片里这只小狗看起来很可爱。"),
            ],
            "word_family": ["lovely（近义词，可爱的）；cuteness（名词，可爱）。"],
            "memory_tip": "以不发音 e 结尾，比较级直接加 -r/-st：cute → cuter → cutest。",
        },
        {
            "term": "thick",
            "ipa": "/θɪk/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "having a large distance between two sides; dense",
                            "zh": "厚的；浓的；茂密的",
                            "ex_en": "Wear a thick coat because it is cold outside.",
                            "ex_zh": "外面冷，穿件厚外套吧。",
                        }
                    ],
                    "comparison": "thicker；thickest",
                    "antonyms": "thin（薄的；瘦的）",
                }
            ],
            "phrases": [
                ("a thick forest", "茂密的森林", "The birds flew over a thick forest.", "鸟儿飞过一片茂密的森林。"),
            ],
            "word_family": ["thickness（名词，厚度）；thickly（副词，厚地）。"],
            "memory_tip": "thick（厚的）和 thin（薄的）是一组高频反义词。",
        },
        {
            "term": "close",
            "ipa": "/kləʊs/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 形容词/副词 adjective & adverb (/kləʊs/)",
                    "senses": [
                        {
                            "en": "near in distance, time, or relationship",
                            "zh": "近的；接近的；亲密的",
                            "ex_en": "We live close to nature in the countryside.",
                            "ex_zh": "我们在乡下生活得亲近自然。",
                        }
                    ],
                    "comparison": "closer；closest",
                    "antonyms": "far（远的）；distant（疏远的）",
                },
                {
                    "heading": "2. 动词 verb (/kləʊz/)",
                    "senses": [
                        {
                            "en": "to shut something",
                            "zh": "关闭；合上",
                            "ex_en": "Please close the window before leaving.",
                            "ex_zh": "离开前请关上窗户。",
                        }
                    ],
                    "verb_type": "及物/不及物动词",
                    "forms": "close — closed — closed，规则变化",
                },
            ],
            "phrases": [
                ("be close to", "离……近；与……亲近", "Our school is close to the metro station.", "我们学校离地铁站很近。"),
                ("stay close to nature", "亲近自然", "Camping helps us stay close to nature.", "露营帮助我们亲近自然。"),
            ],
            "word_family": ["closely（副词，密切地）；closed（形容词，关闭的）。"],
            "memory_tip": "同形异音词：作“近的/亲密的”读 /kləʊs/（清音 s），作动词“关闭”读 /kləʊz/（浊音 z）。",
        },
        {
            "term": "engine",
            "ipa": "/ˈendʒɪn/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "the part of a machine or vehicle that produces power to make it move",
                            "zh": "发动机；引擎",
                            "ex_en": "The plane's engine stopped working during the storm.",
                            "ex_zh": "暴风雨中飞机的发动机停止了运转。",
                        }
                    ],
                    "countability": "可数；engine → engines",
                }
            ],
            "phrases": [
                ("search engine", "搜索引擎", "Students often use a search engine to find information.", "学生常使用搜索引擎查找资料。"),
            ],
            "word_family": ["engineer（名词，工程师）。"],
            "memory_tip": "engine（发动机）+ -er → engineer（工程师）。",
        },
        {
            "term": "clearly",
            "ipa": "/ˈklɪəli/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "副词 adverb",
                    "senses": [
                        {
                            "en": "in a way that is easy to see, hear, or understand; obviously",
                            "zh": "清楚地；显然",
                            "ex_en": "Please speak clearly so everyone can hear you.",
                            "ex_zh": "请说清楚些，让每个人都能听见。",
                        }
                    ],
                    "comparison": "more clearly；most clearly",
                }
            ],
            "phrases": [
                ("see clearly", "看清楚", "Without glasses, I cannot see the board clearly.", "不戴眼镜我看清不了黑板。"),
            ],
            "word_family": ["clear（形容词/动词，清楚的；清理）；clearness（名词，清晰）。"],
            "memory_tip": "clear（清楚的）加 -ly 变副词 clearly，常用于句首表“显然”。",
        },
        {
            "term": "remember",
            "ipa": "/rɪˈmembə(r)/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to keep a fact, person, or event in your mind",
                            "zh": "记住；想起；记得",
                            "ex_en": "I still remember my first day at middle school.",
                            "ex_zh": "我仍然记得我上中学的第一天。",
                        }
                    ],
                    "verb_type": "及物/不及物动词；remember to do / remember doing",
                    "forms": "remember — remembered — remembered，规则变化",
                }
            ],
            "phrases": [
                ("remember to do sth", "记得要做某事（未做）", "Remember to turn off the lights when you leave.", "离开时记得关灯。"),
                ("remember doing sth", "记得做过某事（已做）", "I remember meeting him at the museum.", "我记得在博物馆见过他。"),
            ],
            "word_family": ["memory（名词，记忆；回忆）；forget（反义词，忘记）。"],
            "memory_tip": "中考必考辨析：`remember to do`（动作未做）vs `remember doing`（动作已做）。",
        },
        {
            "term": "message",
            "ipa": "/ˈmesɪdʒ/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a piece of written or spoken information sent from one person to another",
                            "zh": "信息；消息；口信",
                            "ex_en": "The pigeon carried an important message.",
                            "ex_zh": "鸽子带着一条重要信息。",
                        }
                    ],
                    "countability": "可数；message → messages",
                }
            ],
            "phrases": [
                ("take a message", "捎口信", "May I take a message for him?", "要我给他捎个口信吗？"),
                ("leave a message", "留口信", "If she is out, just leave a message.", "如果她不在，就留个口信吧。"),
                ("send a text message", "发短信", "I will send a text message to confirm the time.", "我会发一条短信确认时间。"),
            ],
            "word_family": ["messenger（名词，信使）。"],
            "memory_tip": "注意不可数 `information` 与可数 `message` 的区别（a message / much information）。",
        },
        {
            "term": "tie",
            "ipa": "/taɪ/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 动词 verb",
                    "senses": [
                        {
                            "en": "to fasten or attach something with string, rope, etc.",
                            "zh": "（用线、绳等）系；绑；扎",
                            "ex_en": "He tied the note to the pigeon's leg.",
                            "ex_zh": "他把纸条系在了鸽子的腿上。",
                        }
                    ],
                    "verb_type": "及物动词；tie A to B",
                    "forms": "tie — tied — tied；现在分词 tying（变 ie 为 y 加 -ing）",
                },
                {
                    "heading": "2. 名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a strip of cloth worn around the neck; a strong link",
                            "zh": "领带；纽带；平局",
                            "ex_en": "My father wears a blue tie to work.",
                            "ex_zh": "我爸爸戴着一条蓝色领带去上班。",
                        }
                    ],
                    "countability": "可数；tie → ties",
                },
            ],
            "phrases": [
                ("tie ... to ...", "把……系到……上", "Tie the dog to the post for a moment.", "把狗暂时拴在柱子上。"),
            ],
            "word_family": ["tying（现在分词）；untie（动词，解开）。"],
            "memory_tip": "常考现在分词变化：ie 结尾变 y 加 -ing（tie → tying，同 die → dying、lie → lying）。",
        },
        {
            "term": "return",
            "ipa": "/rɪˈtɜːn/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 动词 verb",
                    "senses": [
                        {
                            "en": "to come or go back to a place; to give something back",
                            "zh": "返回；归还",
                            "ex_en": "We will return to school next Monday.",
                            "ex_zh": "我们下周一返校。",
                        }
                    ],
                    "verb_type": "不及物/及物动词；return to + 地点 / return sth to sb",
                    "forms": "return — returned — returned，规则变化",
                },
                {
                    "heading": "2. 名词 noun（单数/不可数名词）",
                    "senses": [
                        {
                            "en": "the act of coming back or giving back",
                            "zh": "返回；归还；回报",
                            "ex_en": "We waited for the pigeon's return.",
                            "ex_zh": "我们等待着鸽子的归来。",
                        }
                    ],
                },
            ],
            "phrases": [
                ("return to", "返回某地", "She returned to her hometown after college.", "她大学毕业后回到了家乡。"),
                ("in return", "作为回报", "He helped me, so I bought him a book in return.", "他帮了我，所以我买了一本书作为回报。"),
            ],
            "word_family": ["re-（回）+ turn（转）→ 转回来，即“返回；归还”。"],
            "memory_tip": "易错点：`return` 已包含“回”的意思，后面绝对不能再加 back（不能说 return back）。",
        },
        {
            "term": "worried",
            "ipa": "/ˈwʌrid/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "thinking about unpleasant things and feeling anxious",
                            "zh": "担心的；焦虑的",
                            "ex_en": "Don't be worried about the test.",
                            "ex_zh": "别担心这次考试。",
                        }
                    ],
                    "comparison": "more worried；most worried",
                    "antonyms": "relaxed（放松的）；calm（平静的）",
                }
            ],
            "phrases": [
                ("be worried about", "对……感到担心", "His parents are worried about his health.", "他的父母担心他的健康。"),
            ],
            "word_family": ["worry（动词/名词，担心）；worrying（形容词，令人担心的）。"],
            "memory_tip": "区分 `worry about`（动词短语）与 `be worried about`（形容词短语）。",
        },
        {
            "term": "young",
            "ipa": "/jʌŋ/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "having lived or existed for only a short time",
                            "zh": "年轻的；幼小的",
                            "ex_en": "You look really young in this photo.",
                            "ex_zh": "你在这张照片里显得很年轻。",
                        }
                    ],
                    "comparison": "younger；youngest",
                    "antonyms": "old（年老的）",
                }
            ],
            "phrases": [
                ("at a young age", "在年轻时；年纪很小的时候", "Mozart began writing music at a young age.", "莫扎特在很小的时候就开始作曲了。"),
                ("the young", "年轻人（复数概念）", "We should respect the old and care for the young.", "我们应该尊老爱幼。"),
            ],
            "word_family": ["youth（名词，青春；青年时期）。"],
            "memory_tip": "`the + 形容词` 表示一类人，如 `the young` 作主语时谓语动词用复数。",
        },
        {
            "term": "thirsty",
            "ipa": "/ˈθɜːsti/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "needing or wanting something to drink",
                            "zh": "渴的；口渴的",
                            "ex_en": "After the long walk, everyone felt thirsty.",
                            "ex_zh": "走了很长的路后，大家都觉得渴了。",
                        }
                    ],
                    "comparison": "thirstier；thirstiest",
                }
            ],
            "phrases": [
                ("be thirsty for", "渴望（知识、成功等）", "The students are thirsty for knowledge.", "学生们渴望知识。"),
            ],
            "word_family": ["thirst（名词，口渴；渴望）。"],
            "memory_tip": "词根 thirst（渴）+ -y → thirsty（口渴的），引申短语 `be thirsty for`（渴望……）。",
        },
        {
            "term": "send",
            "ipa": "/send/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to arrange for something to go somewhere, or order someone to go",
                            "zh": "发送；寄；派遣",
                            "ex_en": "They sent a pigeon back to the office with the note.",
                            "ex_zh": "他们派一只鸽子带着纸条飞回办公室。",
                        }
                    ],
                    "verb_type": "及物动词；send sb sth / send sth to sb",
                    "forms": "send — sent — sent，不规则变化",
                }
            ],
            "phrases": [
                ("send sth to sb", "把某物寄/发给某人", "I sent an email to my pen pal yesterday.", "我昨天给笔友发了一封电子邮件。"),
                ("send for", "派人去请", "Send for a doctor right away.", "马上去请医生。"),
                ("send out", "发出；派遣", "The sun sends out light and heat.", "太阳发出光和热。"),
            ],
            "word_family": ["sender（名词，寄件人）。"],
            "memory_tip": "不规则变化 `send — sent — sent`，双宾语结构 `send sb sth = send sth to sb`。",
        },
        {
            "term": "explain",
            "ipa": "/ɪkˈspleɪn/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to make something clear or easy to understand",
                            "zh": "解释；说明",
                            "ex_en": "The teacher explained the grammar rule clearly.",
                            "ex_zh": "老师把这条语法规则解释得很清楚。",
                        }
                    ],
                    "verb_type": "及物/不及物动词；explain sth to sb（不能说 explain sb sth）",
                    "forms": "explain — explained — explained，规则变化",
                }
            ],
            "phrases": [
                ("explain sth to sb", "向某人解释某事", "Could you explain this word to me?", "你能向我解释一下这个词吗？"),
            ],
            "word_family": ["explanation（名词，解释；说明）。"],
            "memory_tip": "高频易错点：explain 不能直接接双宾语，必须用 `explain sth to sb`。",
        },
        # Standalone exam phrases for Unit 4
        {
            "term": "take care of",
            "ipa": "/teɪk keər ɒv/",
            "stars": 5,
            "section": "Section A Part 1",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "to look after someone or something",
                            "zh": "照顾；照料",
                            "ex_en": "Take care of animals and plants because we cannot live without them.",
                            "ex_zh": "善待照料动植物，因为没有它们我们无法生存。",
                        }
                    ],
                    "notes": ["同义短语为 `look after` / `care for`；“好好照顾”可说 `take good care of`。"],
                }
            ],
            "phrases": [
                ("take care of", "照顾；照料", "She helps take care of her little brother.", "她帮忙照顾她的小弟弟。"),
            ],
            "word_family": ["care（名词/动词，照料；关心）；careful（形容词，细心的）。"],
            "memory_tip": "同义替换常考：`take care of` = `look after`。",
        },
        {
            "term": "in fact",
            "ipa": "/ɪn fækt/",
            "stars": 5,
            "section": "Section B Part 1",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "used to emphasize what is really true",
                            "zh": "事实上；实际上",
                            "ex_en": "The task looks easy, but in fact it takes hours.",
                            "ex_zh": "这项任务看起来简单，实际上要花好几个小时。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("in fact", "事实上", "In fact, bees help pollinate many plants.", "事实上，蜜蜂帮助许多植物授粉。"),
            ],
            "word_family": ["fact（名词，事实）；actually（副词，事实上）。"],
            "memory_tip": "in fact = actually，在完形填空和阅读中常用于引出补充或转折事实。",
        },
        {
            "term": "not ... anymore",
            "ipa": "/nɒt ... ˌeniˈmɔː(r)/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定搭配 phrase",
                    "senses": [
                        {
                            "en": "no longer; not happening or true now",
                            "zh": "不再……",
                            "ex_en": "He did not feel afraid anymore.",
                            "ex_zh": "他不再感到害怕了。",
                        }
                    ],
                    "notes": ["可写作 `not ... any more` 或 `not ... anymore`，同义表达为 `no longer`。"],
                }
            ],
            "phrases": [
                ("not ... anymore", "再也不……", "She doesn't waste food anymore.", "她再也不浪费食物了。"),
            ],
            "word_family": ["no more（不再）；no longer（不再，常放实义动词前）。"],
            "memory_tip": "not 放在助动词/be 动词后，anymore 放在句末。",
        },
    ],
}
