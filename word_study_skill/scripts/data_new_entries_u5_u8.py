#!/usr/bin/env python3
"""Standard word-study entries for missing Unit 5-8 words and standalone review phrases."""

from __future__ import annotations

UNIT_5_TO_8_ENTRIES: dict[int, list[dict]] = {
    5: [
        {
            "term": "fat",
            "ipa": "/fæt/",
            "stars": 5,
            "section": "Section B Part 1",
            "pos": [
                {
                    "heading": "1. 形容词 adjective",
                    "senses": [
                        {
                            "en": "weighing too much or having a lot of extra flesh",
                            "zh": "肥胖的；肥的",
                            "ex_en": "Eating too many sweet snacks may make you fat.",
                            "ex_zh": "吃太多甜食可能会让你发胖。",
                        }
                    ],
                    "comparison": "fatter；fattest（双写 t）",
                    "antonyms": "thin（瘦的）；slim（苗条的）",
                },
                {
                    "heading": "2. 名词 noun（不可数名词）",
                    "senses": [
                        {
                            "en": "an oily substance found in food or under the skin",
                            "zh": "脂肪；油脂",
                            "ex_en": "Milk and butter contain some fat.",
                            "ex_zh": "牛奶和黄油含有一定脂肪。",
                        }
                    ],
                    "countability": "不可数；作物质名词通常无复数",
                },
            ],
            "phrases": [
                ("low-fat food", "低脂食物", "Doctors advise us to choose low-fat food.", "医生建议我们选择低脂食物。"),
            ],
            "word_family": ["fat → fatter → fattest（双写 t）；fatty（形容词，含脂肪的）。"],
            "memory_tip": "重读闭音节单元音加单辅音结尾：fat → fatter → fattest。",
        },
        {
            "term": "tasty",
            "ipa": "/ˈteɪsti/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "having a pleasant flavour; delicious",
                            "zh": "美味的；可口的",
                            "ex_en": "The steamed fish looked simple, yet it was very tasty.",
                            "ex_zh": "清蒸鱼看起来简单，但非常美味。",
                        }
                    ],
                    "comparison": "tastier；tastiest",
                    "antonyms": "tasteless（无味的）",
                }
            ],
            "phrases": [
                ("tasty food", "美味的食物", "Our host family cooked some tasty food for us.", "寄宿家庭为我们做了些美味的食物。"),
            ],
            "word_family": ["taste（动词/名词，品尝；味道）；tasteless（形容词，无味的）。"],
            "memory_tip": "taste（味道）去 e 加 -y → tasty（美味的）。",
        },
        {
            "term": "pound",
            "ipa": "/paʊnd/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a unit of weight (about 0.454 kg); the British unit of money",
                            "zh": "磅（重量单位）；英镑",
                            "ex_en": "We bought two pounds of apples at the market.",
                            "ex_zh": "我们在市场买了两磅苹果。",
                        }
                    ],
                    "countability": "可数；pound → pounds",
                }
            ],
            "phrases": [
                ("a pound of", "一磅……", "The recipe calls for a pound of flour.", "食谱需要一磅面粉。"),
            ],
            "word_family": ["pound（作动词可表示“猛击；捣碎”）。"],
            "memory_tip": "一词两义常考：体重/食物重量单位“磅”，以及英国货币单位“英镑”。",
        },
        {
            "term": "dried",
            "ipa": "/draɪd/",
            "stars": 3,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "having had all the water or liquid removed so it lasts longer",
                            "zh": "干的；脱水的；晒干的",
                            "ex_en": "Add some dried fruit to the cake mixture.",
                            "ex_zh": "往蛋糕面糊里加一些果干。",
                        }
                    ],
                    "comparison": "通常不用于比较级",
                    "antonyms": "fresh（新鲜的）；wet（湿的）",
                }
            ],
            "phrases": [
                ("dried fruit", "果干", "Dried fruit is a healthy snack.", "果干是一种健康的零食。"),
            ],
            "word_family": ["dry（形容词/动词，干的；弄干，dried — dried）。"],
            "memory_tip": "由动词 dry（弄干）的过去分词 dried 转化而来的形容词，表示“晒干/脱水的”。",
        },
        {
            "term": "can",
            "ipa": "/kæn/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a closed metal container for food or drink (AmE; BrE tin)",
                            "zh": "（美）罐子；金属罐头",
                            "ex_en": "Open a can of tomatoes for the soup.",
                            "ex_zh": "打开一罐番茄来做汤。",
                        }
                    ],
                    "countability": "可数；can → cans",
                },
                {
                    "heading": "2. 情态动词 modal verb",
                    "senses": [
                        {
                            "en": "to be able to; to be allowed to",
                            "zh": "能；可以",
                            "ex_en": "Can you pass me the spoon?",
                            "ex_zh": "你能把勺子递给我吗？",
                        }
                    ],
                    "verb_type": "情态动词；过去式 could，后接动词原形",
                    "forms": "can — could（过去式）",
                },
            ],
            "phrases": [
                ("a can of", "一罐……", "There is a can of juice in the fridge.", "冰箱里有一罐果汁。"),
            ],
            "word_family": ["canned（形容词，罐装的）；英式对应词 tin（罐头）。"],
            "memory_tip": "作名词表“金属罐/罐头”，量词搭配 `a can of ...`。",
        },
        {
            "term": "pot",
            "ipa": "/pɒt/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a deep round container used for cooking food or holding plants",
                            "zh": "锅；壶；盆",
                            "ex_en": "Put the water into a large pot and boil it.",
                            "ex_zh": "把水倒进一个大锅里烧开。",
                        }
                    ],
                    "countability": "可数；pot → pots",
                }
            ],
            "phrases": [
                ("a pot of", "一锅/一壶……", "My father made a pot of hot tea.", "我爸爸沏了一壶热茶。"),
                ("hot pot", "火锅", "Sichuan hot pot is famous all over China.", "四川火锅全中国闻名。"),
            ],
            "word_family": ["teapot（名词，茶壶）；flowerpot（名词，花盆）。"],
            "memory_tip": "记合成词：`teapot`（茶壶）、`flowerpot`（花盆）、`hot pot`（火锅）。",
        },
        {
            "term": "serve",
            "ipa": "/sɜːv/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to give food or drink to someone during a meal",
                            "zh": "端上（食物/饮料）；招待",
                            "ex_en": "Waiters served the guests warm soup.",
                            "ex_zh": "服务员给客人端上了热汤。",
                        },
                        {
                            "en": "to work for or provide a service to people",
                            "zh": "服务；效力于",
                            "ex_en": "Volunteers serve the local community.",
                            "ex_zh": "志愿者们为当地社区服务。",
                        },
                    ],
                    "verb_type": "及物/不及物动词；serve sb sth / serve sth to sb",
                    "forms": "serve — served — served，规则变化",
                }
            ],
            "phrases": [
                ("serve sth to sb", "把某物端给某人", "They served steamed fish to the visitors.", "他们给来访者端上了清蒸鱼。"),
                ("serve as", "充当；担任", "The big room serves as our dining hall.", "这间大屋子充当我们的餐厅。"),
            ],
            "word_family": ["service（名词，服务）；servant（名词，仆人；佣人）。"],
            "memory_tip": "serve（动词，服务）→ service（名词，服务）→ servant（名词，仆人）。",
        },
        {
            "term": "flat",
            "ipa": "/flæt/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 形容词 adjective",
                    "senses": [
                        {
                            "en": "smooth and level, with no high parts or slopes",
                            "zh": "平的；扁平的",
                            "ex_en": "Pizza is a kind of flat bread with toppings.",
                            "ex_zh": "披萨是一种上面放配料的扁平烤饼。",
                        }
                    ],
                    "comparison": "flatter；flattest（双写 t）",
                },
                {
                    "heading": "2. 名词 noun（可数名词，英式）",
                    "senses": [
                        {
                            "en": "a set of rooms for living in, usually on one floor (AmE apartment)",
                            "zh": "公寓套房（英式）",
                            "ex_en": "They live in a small flat near the station.",
                            "ex_zh": "他们住在车站附近的一套小公寓里。",
                        }
                    ],
                    "countability": "可数；flat → flats",
                },
            ],
            "phrases": [
                ("flat bread", "扁平饼；大饼", "Workers ate flat bread with cheese for lunch.", "工人们午餐吃配了奶酪的烤饼。"),
            ],
            "word_family": ["apartment（美式，公寓套房）。"],
            "memory_tip": "一词两考：形容词表“平的”（flatter/flattest），英式名词等于美式 apartment（公寓）。",
        },
        {
            "term": "area",
            "ipa": "/ˈeəriə/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a part of a place, town, or country; the size of a flat surface",
                            "zh": "地区；区域；面积",
                            "ex_en": "This area is famous for its delicious snacks.",
                            "ex_zh": "这个地区以美味小吃闻名。",
                        }
                    ],
                    "countability": "可数；area → areas",
                }
            ],
            "phrases": [
                ("in this area", "在这个地区", "There are many green parks in this area.", "这个地区有许多绿色公园。"),
                ("dining area", "用餐区", "Please keep the dining area clean.", "请保持用餐区整洁。"),
            ],
            "word_family": ["region（近义词，地区）；district（区；行政区）。"],
            "memory_tip": "常用搭配 `in the area`（在这一带/地区）、`living area`（居住区）。",
        },
        {
            "term": "topping",
            "ipa": "/ˈtɒpɪŋ/",
            "stars": 3,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "food such as cheese, sauce, or fruit put on top of another food",
                            "zh": "（食品上的）浇头；配料",
                            "ex_en": "What pizza toppings do you like best?",
                            "ex_zh": "你最喜欢披萨上的什么配料？",
                        }
                    ],
                    "countability": "可数；topping → toppings",
                }
            ],
            "phrases": [
                ("pizza toppings", "披萨配料", "Tomatoes and cheese are popular pizza toppings.", "番茄和奶酪是受欢迎的披萨配料。"),
            ],
            "word_family": ["top（名词/动词，顶部；盖在上面）+ -ing（双写 p）。"],
            "memory_tip": "top（顶部）双写 p 加 -ing → 放在食物顶部上的“浇头/配料”。",
        },
        {
            "term": "modern",
            "ipa": "/ˈmɒdn/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "belonging to the present time or recent times; new in style",
                            "zh": "现代的；当代的；现代化的",
                            "ex_en": "Modern technology makes communication faster.",
                            "ex_zh": "现代科技让沟通变得更快。",
                        }
                    ],
                    "comparison": "more modern；most modern",
                    "antonyms": "ancient（古代的）；traditional（传统的）",
                }
            ],
            "phrases": [
                ("modern life", "现代生活", "Computers play a big role in modern life.", "电脑在现代生活中发挥着重要作用。"),
                ("modern technology", "现代科技", "Modern technology helps doctors save more lives.", "现代科技帮助医生拯救更多生命。"),
            ],
            "word_family": ["modernize（动词，使现代化）；ancient（反义词，古代的）。"],
            "memory_tip": "把 modern（现代的）与 Unit 1 的 ancient（古代的）成对反义记忆。",
        },
        {
            "term": "photograph",
            "ipa": "/ˈfəʊtəɡrɑːf/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a picture taken using a camera (short form: photo)",
                            "zh": "照片；相片",
                            "ex_en": "She showed me a photograph of her family.",
                            "ex_zh": "她给我看了一张她的全家福照片。",
                        }
                    ],
                    "countability": "可数；photograph → photographs",
                }
            ],
            "phrases": [
                ("take a photograph (of)", "拍（……的）照片", "Tourists like to take photographs of the sunset.", "游客喜欢拍日落的照片。"),
            ],
            "word_family": ["photo（缩写，照片）；photographer（名词，摄影师）；photography（名词，摄影术）。"],
            "memory_tip": "词根 photo-（光）+ graph（画/写）→ 用光线画下的图像，即“照片”。",
        },
        {
            "term": "competition",
            "ipa": "/ˌkɒmpəˈtɪʃn/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数/不可数名词）",
                    "senses": [
                        {
                            "en": "an organized event in which people try to win a prize",
                            "zh": "比赛；竞赛",
                            "ex_en": "She won first prize in the singing competition.",
                            "ex_zh": "她在歌唱比赛中获得了一等奖。",
                        }
                    ],
                    "countability": "表“一场比赛”可数：competition → competitions；表“竞争”不可数",
                }
            ],
            "phrases": [
                ("enter / join a competition", "参加比赛", "He entered a cooking competition last month.", "他上个月参加了一场烹饪比赛。"),
                ("win a competition", "赢得比赛", "Our team worked hard to win the competition.", "我们队努力拼搏以赢得比赛。"),
            ],
            "word_family": ["compete（动词，竞争；比赛）；competitor（名词，参赛者；竞争者）。"],
            "memory_tip": "动词 compete 去 e 加 -ition 变为名词 competition。",
        },
        {
            "term": "style",
            "ipa": "/staɪl/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数/不可数名词）",
                    "senses": [
                        {
                            "en": "a particular way of doing, making, or designing something",
                            "zh": "样式；风格；款式",
                            "ex_en": "I like the simple style of this room.",
                            "ex_zh": "我喜欢这个房间简约的风格。",
                        }
                    ],
                    "countability": "可数；style → styles",
                }
            ],
            "phrases": [
                ("in style", "流行；有风格；气派地", "Traditional clothes are back in style.", "传统服饰又流行起来了。"),
                ("different styles of", "不同风格的……", "There are many different styles of pizza.", "披萨有很多不同的风格。"),
            ],
            "word_family": ["lifestyle（名词，生活方式）；stylish（形容词，时髦的）。"],
            "memory_tip": "结合高频复合词 `lifestyle`（生活方式）一起记忆。",
        },
        {
            "term": "spread",
            "ipa": "/spred/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 动词 verb",
                    "senses": [
                        {
                            "en": "to reach more people or a larger area; to put a soft substance over a surface",
                            "zh": "传播；扩展；涂抹",
                            "ex_en": "Pizza spread to many countries around the world.",
                            "ex_zh": "披萨传播到了世界各地的许多国家。",
                        }
                    ],
                    "verb_type": "及物/不及物动词；spread to / spread A on B",
                    "forms": "spread — spread — spread，不规则变化（AAA 型）",
                },
                {
                    "heading": "2. 名词 noun（不可数/单数名词）",
                    "senses": [
                        {
                            "en": "the growth or movement of something to cover a larger area",
                            "zh": "传播；蔓延",
                            "ex_en": "Good habits help stop the spread of illness.",
                            "ex_zh": "良好的习惯有助于阻止疾病传播。",
                        }
                    ],
                },
            ],
            "phrases": [
                ("spread butter on bread", "把黄油涂在面包上", "Spread some butter on the warm toast.", "在热吐司上涂点黄油。"),
                ("spread to", "传播到……", "The news quickly spread to the whole town.", "消息很快传遍了全镇。"),
            ],
            "word_family": ["spread — spread — spread（与 read — read — read 类似，注意拼写不变，读音均读 /spred/）。"],
            "memory_tip": "三态同形同音：`spread — spread — spread`（/spred/）。",
        },
        {
            "term": "popularity",
            "ipa": "/ˌpɒpjuˈlærəti/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（不可数名词）",
                    "senses": [
                        {
                            "en": "the state of being liked, enjoyed, or supported by many people",
                            "zh": "流行；普及；受欢迎程度",
                            "ex_en": "The popularity of Chinese food is growing worldwide.",
                            "ex_zh": "中国美食的受欢迎程度正在全球范围内上升。",
                        }
                    ],
                    "countability": "不可数；通常无复数",
                }
            ],
            "phrases": [
                ("grow in popularity", "越来越受欢迎", "Online learning is growing in popularity.", "线上学习正变得越来越受欢迎。"),
            ],
            "word_family": ["popular（形容词，受欢迎的；流行的）；unpopular（反义词，不受欢迎的）。"],
            "memory_tip": "形容词 popular + -ity → 抽象名词 popularity（流行度）。",
        },
        # Standalone exam phrases for Unit 5
        {
            "term": "lead to",
            "ipa": "/liːd tuː/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "to cause something to happen or result in something",
                            "zh": "导致；引起；通向",
                            "ex_en": "Poor communication can easily lead to misunderstandings.",
                            "ex_zh": "沟通不畅很容易导致误解。",
                        }
                    ],
                    "notes": ["其中 `to` 是介词，后面接名词、代词或动名词（`lead to doing sth`）。"],
                }
            ],
            "phrases": [
                ("lead to", "导致；引起", "Hard work leads to success.", "努力工作通向成功。"),
            ],
            "word_family": ["lead（动词，引导；导致，led — led）；leader（名词，领导者）。"],
            "memory_tip": "写作黄金因果短语：`A leads to B`（A 导致 B），注意 lead 的过去式为 led。",
        },
        {
            "term": "go back to",
            "ipa": "/ɡəʊ bæk tuː/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "to have existed since a time in the past; to return to a place",
                            "zh": "追溯到；回到",
                            "ex_en": "The history of pizza goes back to ancient times.",
                            "ex_zh": "披萨的历史可以追溯到古代。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("go back to", "追溯到；回到", "This tradition goes back to the Song Dynasty.", "这一传统可以追溯到宋代。"),
            ],
            "word_family": ["date back to（同义表达，追溯到）。"],
            "memory_tip": "介绍历史文化或美食起源时，常用 `go back to`（追溯到……）。",
        },
    ],
    6: [
        {
            "term": "collect",
            "ipa": "/kəˈlekt/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to gather things together as a hobby or for study",
                            "zh": "收集；采集",
                            "ex_en": "The ants worked hard to collect food for winter.",
                            "ex_zh": "蚂蚁们努力为冬天收集食物。",
                        }
                    ],
                    "verb_type": "及物动词；collect + 名词",
                    "forms": "collect — collected — collected，规则变化",
                }
            ],
            "phrases": [
                ("collect stamps / coins", "集邮/收集硬币", "My uncle likes to collect old stamps.", "我叔叔喜欢收集旧邮票。"),
            ],
            "word_family": ["collection（名词，收藏品；收集）；collector（名词，收藏家）。"],
            "memory_tip": "collect（动词）→ collection（名词，收藏）→ collector（名词，收藏家）。",
        },
        {
            "term": "corn",
            "ipa": "/kɔːn/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（不可数名词）",
                    "senses": [
                        {
                            "en": "a tall plant grown for its yellow seeds, used as food; grain",
                            "zh": "谷物；玉米",
                            "ex_en": "Farmers grow corn and wheat on the farmland.",
                            "ex_zh": "农民们在农田里种植玉米和小麦。",
                        }
                    ],
                    "countability": "不可数；作粮食/作物统称通常无复数",
                }
            ],
            "phrases": [
                ("sweet corn", "甜玉米", "We bought some fresh sweet corn.", "我们买了一些新鲜甜玉米。"),
            ],
            "word_family": ["popcorn（名词，爆米花）。"],
            "memory_tip": "pop（爆开）+ corn（玉米）= popcorn（爆米花）。",
        },
        {
            "term": "violin",
            "ipa": "/ˌvaɪəˈlɪn/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a wooden musical instrument with four strings played with a bow",
                            "zh": "小提琴",
                            "ex_en": "She practises playing the violin every evening.",
                            "ex_zh": "她每天晚上练习拉小提琴。",
                        }
                    ],
                    "countability": "可数；violin → violins",
                }
            ],
            "phrases": [
                ("play the violin", "拉小提琴", "He started to play the violin at the age of six.", "他六岁开始拉小提琴。", "西洋乐器名词前必须加定冠词 the：`play the violin`。"),
            ],
            "word_family": ["violinist（名词，小提琴手）。"],
            "memory_tip": "中考语法必考：演奏乐器加 `the`（`play the violin`），球类运动不加 `the`。",
        },
        {
            "term": "join",
            "ipa": "/dʒɔɪn/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to become a member of a group or club; to take part in an activity with others",
                            "zh": "加入；参加",
                            "ex_en": "Would you like to join our English club?",
                            "ex_zh": "你想加入我们的英语社团吗？",
                        }
                    ],
                    "verb_type": "及物动词；join + 组织/人 / join in + 活动",
                    "forms": "join — joined — joined，规则变化",
                }
            ],
            "phrases": [
                ("join sb in doing sth", "加入某人一起做某事", "Come and join us in playing games.", "过来和我们一起玩游戏吧。"),
                ("join in", "参加（活动）", "Everyone joined in the singing.", "每个人都加入到了合唱中。"),
            ],
            "word_family": ["对比记忆：`join`（加入组织/群体）vs `join in` / `take part in`（参加活动/比赛）。"],
            "memory_tip": "记考点：`join the club`（入团/入队）直接加组织；参加活动用 `join in` 或 `take part in`。",
        },
        {
            "term": "silent",
            "ipa": "/ˈsaɪlənt/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "completely quiet; without any sound or speaking",
                            "zh": "寂静的；安静的；沉默的",
                            "ex_en": "The reading room was completely silent.",
                            "ex_zh": "阅览室里鸦雀无声。",
                        }
                    ],
                    "comparison": "more silent；most silent",
                    "antonyms": "noisy（吵闹的）",
                }
            ],
            "phrases": [
                ("keep silent", "保持沉默/安静", "Please keep silent during the exam.", "考试期间请保持安静。"),
            ],
            "word_family": ["silence（名词，沉默；寂静）；silently（副词，默默地）。"],
            "memory_tip": "形容词 silent（t 结尾）→ 名词 silence（ce 结尾）；短语 `in silence` = `silently`。",
        },
        {
            "term": "arrive",
            "ipa": "/əˈraɪv/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to reach a place at the end of a journey",
                            "zh": "到达；抵达",
                            "ex_en": "We arrived at the airport ten minutes early.",
                            "ex_zh": "我们提前十分钟到达了机场。",
                        }
                    ],
                    "verb_type": "不及物动词；arrive at + 小地点 / arrive in + 大地点（接 home/here/there 不加介词）",
                    "forms": "arrive — arrived — arrived，规则变化",
                }
            ],
            "phrases": [
                ("arrive at", "到达（小地点，如车站、学校）", "The train arrived at the station on time.", "火车准时到达了车站。"),
                ("arrive in", "到达（大地点，如城市、国家）", "They will arrive in Beijing tomorrow.", "他们明天将抵达北京。"),
            ],
            "word_family": ["arrival（名词，到达；到来）。"],
            "memory_tip": "中考高频对比：`arrive in`（大地点）/ `arrive at`（小地点）/ `get to` / `reach`（直接加地点）。",
        },
        {
            "term": "poor",
            "ipa": "/pɔː(r)/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "having very little money; deserving sympathy; of low quality",
                            "zh": "贫穷的；可怜的；差的",
                            "ex_en": "The poor grasshopper had no food in winter.",
                            "ex_zh": "可怜的蚱蜢在冬天没有食物。",
                        }
                    ],
                    "comparison": "poorer；poorest",
                    "antonyms": "rich（富有的）",
                }
            ],
            "phrases": [
                ("be poor in / at", "在……方面薄弱/匮乏", "He used to be poor at maths, but now he does well.", "他过去数学不好，但现在学得很好。"),
            ],
            "word_family": ["the poor（穷人，作主语时谓语用复数）。"],
            "memory_tip": "常用表达 `be poor at`（不擅长），反义为 `be good at`。",
        },
        {
            "term": "wood",
            "ipa": "/wʊd/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（不可数/可数名词）",
                    "senses": [
                        {
                            "en": "the hard material that trees are made of",
                            "zh": "木头；木材（不可数）",
                            "ex_en": "This table is made of wood.",
                            "ex_zh": "这张桌子是木头做的。",
                        },
                        {
                            "en": "a small area of trees (usually plural: woods)",
                            "zh": "树林；小森林（常用复数 woods）",
                            "ex_en": "They took a walk in the woods.",
                            "ex_zh": "他们在树林里散了步。",
                        },
                    ],
                    "countability": "表“木头”不可数；表“树林”常用复数 woods",
                }
            ],
            "phrases": [
                ("be made of wood", "由木头制成", "The old bridge is made of wood.", "那座老桥是木头建造的。"),
            ],
            "word_family": ["wooden（形容词，木制的）。"],
            "memory_tip": "区分单复数语义：wood（木头，不可数），woods（树林，常用复数）；形容词 wooden（木制的）。",
        },
        {
            "term": "lovely",
            "ipa": "/ˈlʌvli/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "very pleasant, enjoyable, or attractive",
                            "zh": "可爱的；令人愉快的；美好的",
                            "ex_en": "What a lovely day for a picnic!",
                            "ex_zh": "去野餐多美好的一天啊！",
                        }
                    ],
                    "comparison": "lovelier；loveliest",
                }
            ],
            "phrases": [
                ("have a lovely time", "玩得非常开心", "We had a lovely time at the party.", "我们在聚会上玩得非常开心。"),
            ],
            "word_family": ["love（动词/名词，爱）；friendly（同构词：名词 + -ly 构成的形容词）。"],
            "memory_tip": "易错点：lovely 虽然以 -ly 结尾，但它是**形容词**，不是副词（同 friendly、lively）。",
        },
        {
            "term": "hear",
            "ipa": "/hɪə(r)/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to receive sounds through your ears; to be told about something",
                            "zh": "听见；听说",
                            "ex_en": "Did you hear someone knock at the door?",
                            "ex_zh": "你听见有人敲门了吗？",
                        }
                    ],
                    "verb_type": "及物/不及物动词；hear sb do/doing sth",
                    "forms": "hear — heard — heard，不规则变化",
                }
            ],
            "phrases": [
                ("hear from sb", "收到某人的来信/消息", "I haven't heard from my pen friend for months.", "我好几个月没收到笔友的来信了。"),
                ("hear of / about", "听说", "Have you ever heard of this story?", "你听说过这个故事吗？"),
                ("hear sb do / doing sth", "听见某人做/正在做某事", "I heard someone singing in the next room.", "我听见隔壁房间有人在唱歌。"),
            ],
            "word_family": ["hearing（名词，听力）；listen（对比：listen 强调“听的动作”，hear 强调“听的结果”）。"],
            "memory_tip": "不规则变化 `hear — heard — heard`（/hɪə(r)/ → /hɜːd/）；区分 `hear from`（收信）与 `hear of`（听说）。",
        },
        {
            "term": "knock",
            "ipa": "/nɒk/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 动词 verb",
                    "senses": [
                        {
                            "en": "to hit a door or something hard to get attention",
                            "zh": "敲；击",
                            "ex_en": "Always knock on the door before you enter.",
                            "ex_zh": "进去之前总是要先敲门。",
                        }
                    ],
                    "verb_type": "不及物/及物动词；knock at / on the door",
                    "forms": "knock — knocked — knocked，规则变化",
                },
                {
                    "heading": "2. 名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a sound or hit made by knocking",
                            "zh": "敲击声；敲打",
                            "ex_en": "There was a loud knock at the door.",
                            "ex_zh": "门上响起了很大的敲门声。",
                        }
                    ],
                    "countability": "可数；knock → knocks",
                },
            ],
            "phrases": [
                ("knock on / at the door", "敲门", "Someone is knocking at the door.", "有人正在敲门。"),
                ("knock down", "撞倒；拆除", "Be careful not to knock down the glasses.", "小心别把玻璃杯碰倒了。"),
            ],
            "word_family": ["词首字母 k 不发音：knock /nɒk/（同 know、knife、knee）。"],
            "memory_tip": "记住 kn- 开头字母 k 不发音；敲门用 `knock at/on the door`。",
        },
        # Standalone exam phrases for Unit 6
        {
            "term": "grow up",
            "ipa": "/ɡrəʊ ʌp/",
            "stars": 5,
            "section": "Section A Part 1",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "短语动词 phrasal verb",
                    "senses": [
                        {
                            "en": "to develop from a child into an adult",
                            "zh": "长大；成长",
                            "ex_en": "What do you want to be when you grow up?",
                            "ex_zh": "你长大后想成为什么？",
                        }
                    ],
                }
            ],
            "phrases": [
                ("grow up", "长大；成长", "She wants to be an engineer when she grows up.", "她长大后想成为一名工程师。"),
            ],
            "word_family": ["grow（动词，生长；种植，grew — grown）；growth（名词，成长）。"],
            "memory_tip": "grow（生长）+ up（向上）→ 长大成人。",
        },
        {
            "term": "be sure about",
            "ipa": "/biː ʃʊər əˈbaʊt/",
            "stars": 5,
            "section": "Section A Part 2",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "to feel certain about something",
                            "zh": "对……有把握；确信",
                            "ex_en": "I am not sure about the answer yet.",
                            "ex_zh": "我对这个答案还没有把握。",
                        }
                    ],
                    "notes": ["也常搭配 `be sure of`、`be sure to do sth`（一定会做某事）。"],
                }
            ],
            "phrases": [
                ("be sure about", "对……有把握", "Are you sure about your plan for the future?", "你对自己的未来计划有把握吗？"),
            ],
            "word_family": ["sure（形容词，确定的）；make sure（确保）。"],
            "memory_tip": "对比：`make sure`（动作：确保）vs `be sure about/of`（状态：对……有把握）。",
        },
        {
            "term": "in the future",
            "ipa": "/ɪn ðə ˈfjuːtʃə(r)/",
            "stars": 5,
            "section": "Section A Part 2",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "in the time that will come after the present",
                            "zh": "在将来；未来",
                            "ex_en": "Robots will help humans more in the future.",
                            "ex_zh": "将来机器人会更多地帮助人类。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("in the future", "在将来", "What will cities look like in the future?", "未来的城市会是什么样子？"),
            ],
            "word_family": ["future（名词/形容词，未来；将来的）；in future（今后，偏重从现在起）。"],
            "memory_tip": "一般将来时（will / be going to）的高频时间状语标志：`in the future`。",
        },
        {
            "term": "prepare for",
            "ipa": "/prɪˈpeə(r) fɔː(r)/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "to make yourself or something ready for an event or activity",
                            "zh": "为……做准备",
                            "ex_en": "We are working hard to prepare for the final exam.",
                            "ex_zh": "我们正努力学习以准备期末考试。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("prepare for sth", "为某事做准备", "Students prepare for the coming test.", "学生们为即将到来的考试做准备。"),
                ("prepare to do sth", "准备做某事", "The team is preparing to start the project.", "团队正准备启动这个项目。"),
            ],
            "word_family": ["prepare（动词，准备）；preparation（名词，准备）。"],
            "memory_tip": "同义短语：`prepare for` = `get ready for`。",
        },
        {
            "term": "too ... to ...",
            "ipa": "/tuː ... tuː/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定句型 pattern",
                    "senses": [
                        {
                            "en": "more than is good or possible, so something cannot happen",
                            "zh": "太……而不能……",
                            "ex_en": "He was too tired to walk any further.",
                            "ex_zh": "他太累了，走不动了。",
                        }
                    ],
                    "notes": ["中考常考同义句转换：`too + adj/adv + to do` = `so + adj/adv + that sb can't ...` = `not + 反义adj + enough to do`。"],
                }
            ],
            "phrases": [
                ("too ... to ...", "太……而不能……", "The box is too heavy for the boy to carry.", "这个箱子太重了，那个男孩搬不动。"),
            ],
            "word_family": ["`so ... that ...`（如此……以至于……）；`adj + enough to do`（足够……去做某事）。"],
            "memory_tip": "形式肯定表否定意义：`too ... to ...` 翻译成“太……而不能……”。",
        },
    ],
    7: [
        {
            "term": "farmland",
            "ipa": "/ˈfɑːmlænd/",
            "stars": 3,
            "section": "Section A Part 1",
            "pos": [
                {
                    "heading": "名词 noun（不可数名词）",
                    "senses": [
                        {
                            "en": "land that is used for farming or growing crops",
                            "zh": "农田；耕地",
                            "ex_en": "We must protect farmland to grow enough food.",
                            "ex_zh": "我们必须保护农田以种植足够的粮食。",
                        }
                    ],
                    "countability": "不可数；通常无复数",
                }
            ],
            "phrases": [
                ("protect farmland", "保护农田", "New laws help protect green farmland.", "新法律有助于保护绿色农田。"),
            ],
            "word_family": ["farm（农场）+ land（土地）= farmland（农田）。"],
            "memory_tip": "合成词拆分：farm（农场）+ land（土地）= 农田（不可数）。",
        },
        {
            "term": "author",
            "ipa": "/ˈɔːθə(r)/",
            "stars": 4,
            "section": "Section B Part 1",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a person who writes a book, article, or story",
                            "zh": "作者；作家",
                            "ex_en": "Who is the author of this sci-fi novel?",
                            "ex_zh": "这本科幻小说的作者是谁？",
                        }
                    ],
                    "countability": "可数；author → authors",
                }
            ],
            "phrases": [
                ("best-selling author", "畅销书作家", "Asimov is a famous sci-fi author.", "阿西莫夫是一位著名的科幻作家。"),
            ],
            "word_family": ["writer（近义词，作家）。"],
            "memory_tip": "author 多指书/文章的“作者”，writer 泛指“作家”。",
        },
        {
            "term": "best-selling",
            "ipa": "/ˌbest ˈselɪŋ/",
            "stars": 3,
            "section": "Section B Part 1",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "sold in very large numbers; very popular in the market",
                            "zh": "最畅销的",
                            "ex_en": "She wrote a best-selling book for teenagers.",
                            "ex_zh": "她写了一本面向青少年的最畅销书。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("best-selling book", "最畅销的书", "This dictionary is a best-selling book this year.", "这本词典是今年最畅销的书。"),
            ],
            "word_family": ["best（最好的）+ selling（销售中的）；best-seller（名词，畅销书）。"],
            "memory_tip": "连字符复合形容词：best（最好）+ selling（卖）→ 卖得最好的（最畅销的）。",
        },
        {
            "term": "vs",
            "ipa": "/ˈvɜːsəs/",
            "stars": 2,
            "section": "Section B Part 1",
            "pos": [
                {
                    "heading": "介词缩写 preposition (versus)",
                    "senses": [
                        {
                            "en": "against; used to compare two teams, ideas, or choices",
                            "zh": "对；对抗；与……相比",
                            "ex_en": "Today's topic is robots vs human workers.",
                            "ex_zh": "今天的讨论话题是机器人对抗人类工人。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("A vs B", "A 对阵/对比 B", "We had a debate on paper books vs e-books.", "我们就纸质书与电子书进行了一场辩论。"),
            ],
            "word_family": ["versus（全拼，介词，对；对抗）。"],
            "memory_tip": "体育比赛或辩论中常见缩写 vs，是 versus 的缩写，意为“对；对抗”。",
        },
        {
            "term": "housework",
            "ipa": "/ˈhaʊswɜːk/",
            "stars": 5,
            "section": "Section B Part 1",
            "pos": [
                {
                    "heading": "名词 noun（不可数名词）",
                    "senses": [
                        {
                            "en": "work such as cleaning, washing, and cooking that is done in the home",
                            "zh": "家务；家务劳动",
                            "ex_en": "Smart robots will help people do housework.",
                            "ex_zh": "智能机器人将帮助人们做家务。",
                        }
                    ],
                    "countability": "不可数；无复数，不能说 a housework",
                }
            ],
            "phrases": [
                ("do housework", "做家务", "Everyone in our family helps do housework.", "我们家的每个人都帮忙做家务。"),
            ],
            "word_family": ["house（房子）+ work（工作）= housework（家务，不可数）；homework（作业，不可数）。"],
            "memory_tip": "注意不可数性：`do housework`（不能加 s），而 `do chores` 常用复数。",
        },
        {
            "term": "travel",
            "ipa": "/ˈtrævl/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 动词 verb",
                    "senses": [
                        {
                            "en": "to make a journey from one place to another",
                            "zh": "旅行；游历",
                            "ex_en": "People might travel into outer space in the future.",
                            "ex_zh": "将来人们或许能去外太空旅行。",
                        }
                    ],
                    "verb_type": "不及物/及物动词",
                    "forms": "travel — travelled/traveled — travelled/traveled（英式双写 l，美式单写 l）",
                },
                {
                    "heading": "2. 名词 noun（不可数名词）",
                    "senses": [
                        {
                            "en": "the activity of travelling",
                            "zh": "旅行；旅游",
                            "ex_en": "Space travel is a popular topic in sci-fi stories.",
                            "ex_zh": "太空旅行是科幻故事里的热门话题。",
                        }
                    ],
                    "countability": "通常不可数；作复数 travels 可指“游记/多次远行”",
                },
            ],
            "phrases": [
                ("travel around the world", "环游世界", "His dream is to travel around the world.", "他的梦想是环游世界。"),
                ("space travel", "太空旅行", "Scientists are studying the future of space travel.", "科学家正在研究太空旅行的未来。"),
            ],
            "word_family": ["traveller（英式）/ traveler（美式）（名词，旅行者）。"],
            "memory_tip": "英式变形双写 l：travel → travelled → travelling。",
        },
        {
            "term": "environment",
            "ipa": "/ɪnˈvaɪrənmənt/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数/不可数名词）",
                    "senses": [
                        {
                            "en": "the natural world of land, water, air, plants, and animals around us",
                            "zh": "环境；自然环境",
                            "ex_en": "We should all take steps to protect the environment.",
                            "ex_zh": "我们都应该采取措施保护环境。",
                        }
                    ],
                    "countability": "指自然环境常作单数 `the environment`",
                }
            ],
            "phrases": [
                ("protect the environment", "保护环境", "Planting trees helps protect the environment.", "种树有助于保护环境。"),
                ("learning environment", "学习环境", "Quiet classrooms create a good learning environment.", "安静的教室营造了良好的学习环境。"),
            ],
            "word_family": ["environmental（形容词，环境的；环保的）。"],
            "memory_tip": "注意拼写容易漏掉的字母 n：en-vi-ron-ment。",
        },
        {
            "term": "servant",
            "ipa": "/ˈsɜːvənt/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a person who works in another person's house, or a robot doing service tasks",
                            "zh": "仆人；佣人",
                            "ex_en": "In old sci-fi stories, robots worked like human servants.",
                            "ex_zh": "在早期的科幻故事里，机器人像人类仆人一样工作。",
                        }
                    ],
                    "countability": "可数；servant → servants",
                }
            ],
            "phrases": [
                ("public servant", "公务员；公仆", "A good official should be a true public servant.", "好官员应当成为真正的公仆。"),
            ],
            "word_family": ["serve（动词，服务）；service（名词，服务）。"],
            "memory_tip": "serve（服务）去 e 加 -ant（表示人）→ servant（服务的人/仆人）。",
        },
        {
            "term": "another",
            "ipa": "/əˈnʌðə(r)/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "限定词/代词 determiner & pronoun",
                    "senses": [
                        {
                            "en": "one more; a different person or thing of the same kind",
                            "zh": "又一；再一；另一（三者及以上的另一个）",
                            "ex_en": "Let's move on to another topic.",
                            "ex_zh": "我们继续讨论另一个话题吧。",
                        }
                    ],
                    "notes": ["`another` 后通常接单数可数名词；`another + 数词 + 复数名词` 表“另外几个”（如 `another two days`）。"],
                }
            ],
            "phrases": [
                ("one another", "互相；彼此", "Classmates should help one another.", "同学们应该互相帮助。"),
                ("another two days", "另外两天", "We need another two days to finish the task.", "我们还需要两天来完成任务。"),
            ],
            "word_family": ["对比区分：`the other`（两者中的另一个）vs `another`（三者及以上中的另一个）。"],
            "memory_tip": "an + other = another，记住“泛指三者以上中的另一个”，后接单数名词。",
        },
        {
            "term": "article",
            "ipa": "/ˈɑːtɪkl/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a piece of writing about a subject in a newspaper, magazine, or website",
                            "zh": "文章；报道",
                            "ex_en": "I read an interesting article about future transport.",
                            "ex_zh": "我读了一篇关于未来交通的有趣文章。",
                        }
                    ],
                    "countability": "可数；article → articles",
                }
            ],
            "phrases": [
                ("write an article", "写一篇文章", "She wrote an article for the school newspaper.", "她为校报写了一篇文章。"),
            ],
            "word_family": ["news article（新闻报道）；语法中也可指“冠词”（a / an / the）。"],
            "memory_tip": "元音开头，表示“一篇文章”用 `an article`。",
        },
        {
            "term": "programme",
            "ipa": "/ˈprəʊɡræm/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a show on television or radio; a plan of activities",
                            "zh": "（电视、广播）节目；计划；活动安排",
                            "ex_en": "There is a science programme on TV tonight.",
                            "ex_zh": "今晚电视上有一个科学节目。",
                        }
                    ],
                    "countability": "可数；programme → programmes",
                }
            ],
            "phrases": [
                ("TV programme", "电视节目", "What is your favourite TV programme?", "你最喜欢的电视节目是什么？"),
            ],
            "word_family": ["program（美式拼写；计算机程序通常也拼作 program）。"],
            "memory_tip": "英式拼写 programme（双 m + e），美式拼写 program。",
            "notes": ["英式常用 programme，美式及计算机“程序”常用 program。"],
        },
        {
            "term": "suggest",
            "ipa": "/səˈdʒest/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "动词 verb",
                    "senses": [
                        {
                            "en": "to put forward an idea or plan for someone to think about",
                            "zh": "建议；提议",
                            "ex_en": "I suggest going to the museum by metro.",
                            "ex_zh": "我建议坐地铁去博物馆。",
                        },
                        {
                            "en": "to show or make an idea seem likely",
                            "zh": "表明；显示；暗示",
                            "ex_en": "The survey suggests that students sleep less on school days.",
                            "ex_zh": "这项调查表明学生在上学日睡眠较少。",
                        },
                    ],
                    "verb_type": "及物动词；suggest doing sth（不能说 suggest sb to do sth）",
                    "forms": "suggest — suggested — suggested，规则变化",
                }
            ],
            "phrases": [
                ("suggest doing sth", "建议做某事", "Our teacher suggests reading for twenty minutes every day.", "老师建议每天阅读二十分钟。"),
            ],
            "word_family": ["suggestion（名词，建议，可数）；advice（不可数名词，建议）。"],
            "memory_tip": "高频易错点：只能说 `suggest doing sth` 或 `suggest that sb (should) do`，不能说 suggest sb to do。",
        },
        {
            "term": "internet",
            "ipa": "/ˈɪntənet/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（常用单数 the internet）",
                    "senses": [
                        {
                            "en": "the global computer network connecting millions of devices",
                            "zh": "互联网；因特网",
                            "ex_en": "We can look up new words on the internet.",
                            "ex_zh": "我们可以在互联网上查阅新单词。",
                        }
                    ],
                    "countability": "通常单数，常加定冠词 the（也可首字母大写 the Internet）",
                }
            ],
            "phrases": [
                ("on the internet", "在网上", "Don't share private information on the internet.", "不要在网上分享私人信息。"),
                ("surf the internet", "上网冲浪", "Teenagers should surf the internet safely.", "青少年应该安全上网。"),
            ],
            "word_family": ["inter-（在……之间）+ net（网）= internet（互联网）；online（在线）。"],
            "memory_tip": "介词固定搭配用 `on the internet`。",
        },
        {
            "term": "invention",
            "ipa": "/ɪnˈvenʃn/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数/不可数名词）",
                    "senses": [
                        {
                            "en": "a new thing or machine that someone has created",
                            "zh": "发明物；发明",
                            "ex_en": "The internet is one of the greatest inventions in modern history.",
                            "ex_zh": "互联网是现代史上最伟大的发明之一。",
                        }
                    ],
                    "countability": "表“具体发明物”可数：invention → inventions",
                }
            ],
            "phrases": [
                ("a great invention", "一项伟大的发明", "Paper-making was a great invention in ancient China.", "造纸术是中国古代的一项伟大发明。"),
            ],
            "word_family": ["invent（动词，发明）；inventor（名词，发明家）。"],
            "memory_tip": "同族三词：`invent`（动词，发明）→ `inventor`（发明家）→ `invention`（发明物）。",
        },
        # Standalone exam phrases for Unit 7
        {
            "term": "for one thing",
            "ipa": "/fɔː(r) wʌn θɪŋ/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "used to introduce one reason out of several",
                            "zh": "首先；一方面（常与 for another 呼应）",
                            "ex_en": "I like reading sci-fi. For one thing, it opens my mind.",
                            "ex_zh": "我喜欢读科幻小说。一方面，它能开拓我的思维。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("for one thing ..., for another ...", "一方面……，另一方面……", "For one thing, it saves time; for another, it is eco-friendly.", "一方面省时，另一方面环保。"),
            ],
            "word_family": ["on the one hand ..., on the other hand ...（另一方面）。"],
            "memory_tip": "写作列举理由的衔接语：`For one thing, ... For another, ...`。",
        },
        {
            "term": "be curious about",
            "ipa": "/biː ˈkjʊəriəs əˈbaʊt/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "wanting to know or learn about something",
                            "zh": "对……好奇",
                            "ex_en": "Children are often curious about outer space.",
                            "ex_zh": "孩子们常常对外太空充满好奇。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("be curious about", "对……感到好奇", "Scientists are curious about how the brain works.", "科学家们对大脑如何工作感到好奇。"),
            ],
            "word_family": ["curious（形容词，好奇的）；curiosity（名词，好奇心）。"],
            "memory_tip": "固定介词搭配 `be curious about sth`。",
        },
        {
            "term": "inspire sb to do sth",
            "ipa": "/ɪnˈspaɪə(r) ˈsʌmbədi tə duː ˈsʌmθɪŋ/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "to give someone the wish and confidence to do something good",
                            "zh": "激励/鼓舞某人做某事",
                            "ex_en": "Sci-fi stories inspire young people to study science.",
                            "ex_zh": "科幻故事激励年轻人学习科学。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("inspire sb to do sth", "激励某人做某事", "Her speech inspired us to work harder.", "她的演讲激励我们更加努力学习。"),
            ],
            "word_family": ["inspire（动词，激励；鼓舞）；inspiration（名词，灵感；鼓舞）。"],
            "memory_tip": "同类型不定式结构：`inspire / encourage sb to do sth`。",
        },
        {
            "term": "run away from",
            "ipa": "/rʌn əˈweɪ frɒm/",
            "stars": 4,
            "section": "Section B Part 2",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "短语动词 phrasal verb",
                    "senses": [
                        {
                            "en": "to leave a place or avoid a problem quickly",
                            "zh": "逃离；逃避；躲避",
                            "ex_en": "Don't run away from your difficulties; face them bravely.",
                            "ex_zh": "不要逃避困难，要勇敢面对它们。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("run away from", "逃离；逃避", "Many people want to run away from city noise.", "许多人想逃离城市的喧嚣。"),
            ],
            "word_family": ["run（ran — run）；keep away from（远离）。"],
            "memory_tip": "run（跑）+ away（离开）+ from（从……）→ 从某处逃离 / 逃避问题。",
        },
    ],
    8: [
        {
            "term": "teenager",
            "ipa": "/ˈtiːneɪdʒə(r)/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a young person aged between 13 and 19",
                            "zh": "青少年",
                            "ex_en": "Good sleep is important for every teenager.",
                            "ex_zh": "良好的睡眠对每位青少年都很重要。",
                        }
                    ],
                    "countability": "可数；teenager → teenagers",
                }
            ],
            "phrases": [
                ("as a teenager", "作为一名青少年", "As a teenager, you should learn to manage your time.", "作为一名青少年，你应该学会管理时间。"),
            ],
            "word_family": ["teen（青少年时期）；thirteen 至 nineteen 均以 -teen 结尾 + age + -er。"],
            "memory_tip": "teen（13–19 岁数字后缀）+ age（年龄）+ -er（人）= teenager（青少年）。",
        },
        {
            "term": "among",
            "ipa": "/əˈmʌŋ/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "介词 preposition",
                    "senses": [
                        {
                            "en": "in the middle of or surrounded by three or more people or things",
                            "zh": "在……之中（三者及以上）",
                            "ex_en": "This app is very popular among teenagers.",
                            "ex_zh": "这款应用程序在青少年中很受欢迎。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("popular among", "在……中受欢迎", "Badminton is popular among middle-school students.", "羽毛球在中学生中很受欢迎。"),
            ],
            "word_family": ["对比区分：`between`（两者之间）vs `among`（三者及以上之中）。"],
            "memory_tip": "中考核心考点：两者之间用 `between`，三者及三者以上之中用 `among`。",
        },
        {
            "term": "survey",
            "ipa": "/ˈsɜːveɪ/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a set of questions asked to many people to find out their opinions or habits",
                            "zh": "调查；民意调查",
                            "ex_en": "We did a survey about students' reading habits.",
                            "ex_zh": "我们做了一项关于学生阅读习惯的调查。",
                        }
                    ],
                    "countability": "可数；survey → surveys",
                }
            ],
            "phrases": [
                ("do / carry out a survey", "做一项调查", "Our class did a survey on social media use.", "我们班做了一项关于社交媒体使用的调查。"),
            ],
            "word_family": ["questionnaire（名词，调查问卷）；research（名词/动词，研究）。"],
            "memory_tip": "常见动词搭配 `do a survey (on/about ...)`。",
        },
        {
            "term": "risk",
            "ipa": "/rɪsk/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 名词 noun（可数/不可数名词）",
                    "senses": [
                        {
                            "en": "the possibility that something bad or dangerous might happen",
                            "zh": "危险；风险",
                            "ex_en": "Sharing your home address online brings a big risk.",
                            "ex_zh": "在网上分享家庭住址会带来很大风险。",
                        }
                    ],
                    "countability": "可数或不可数；risk → risks",
                },
                {
                    "heading": "2. 动词 verb",
                    "senses": [
                        {
                            "en": "to put something in danger of being lost or harmed",
                            "zh": "冒……的风险",
                            "ex_en": "Don't risk losing your account by using a weak password.",
                            "ex_zh": "不要因为使用弱密码而冒丢失账号的风险。",
                        }
                    ],
                    "verb_type": "及物动词；risk doing sth",
                    "forms": "risk — risked — risked，规则变化",
                },
            ],
            "phrases": [
                ("at risk", "处于危险中", "Without protection, wild animals are at risk.", "没有保护，野生动物就处于危险之中。"),
                ("take a risk", "冒险", "Think carefully before you take a risk.", "冒险之前要仔细思考。"),
                ("risk doing sth", "冒险做某事", "He risked missing the train to help the old lady.", "他冒着错过火车的风险去帮助老奶奶。"),
            ],
            "word_family": ["risky（形容词，有风险的）。"],
            "memory_tip": "高频搭配：`at risk`（处于危险中）、`take a risk`（冒险）、`risk doing sth`。",
        },
        {
            "term": "account",
            "ipa": "/əˈkaʊnt/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "an arrangement with an online service or bank to use it with your own name",
                            "zh": "账户；账号",
                            "ex_en": "Never share your account password with strangers.",
                            "ex_zh": "千万不要把你的账号密码告诉陌生人。",
                        }
                    ],
                    "countability": "可数；account → accounts",
                }
            ],
            "phrases": [
                ("open an account", "开立账户", "You need an email address to open an account.", "你需要一个邮箱地址来注册账号。"),
            ],
            "word_family": ["accountant（名词，会计师）。"],
            "memory_tip": "网络语境指“账号”，银行语境指“账户”。",
        },
        {
            "term": "app",
            "ipa": "/æp/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "a computer program designed for a mobile phone or tablet (short for application)",
                            "zh": "应用程序；手机应用",
                            "ex_en": "I use an English learning app to practise listening.",
                            "ex_zh": "我用一款英语学习应用来练习听力。",
                        }
                    ],
                    "countability": "可数；app → apps；单数前用不定冠词 `an`（an app）",
                }
            ],
            "phrases": [
                ("download an app", "下载一个应用程序", "Please download the study app on your tablet.", "请在平板上下载这款学习应用。"),
            ],
            "word_family": ["application（全称，应用程序；申请）。"],
            "memory_tip": "元音音素 /æ/ 开头，表示“一个应用”必须用 `an app`。",
        },
        {
            "term": "easy-to-guess",
            "ipa": "/ˌiːzi tə ˈɡes/",
            "stars": 2,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "simple for other people to figure out or predict",
                            "zh": "容易猜到的",
                            "ex_en": "Avoid using an easy-to-guess password like '123456'.",
                            "ex_zh": "避免使用像“123456”这样容易猜到的密码。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("easy-to-guess password", "容易猜到的密码", "Change any easy-to-guess password right away.", "立刻更换任何容易猜到的密码。"),
            ],
            "word_family": ["easy（容易的）+ to + guess（猜）；类似构词：hard-working（勤奋的）。"],
            "memory_tip": "连字符复合形容词作定语放在名词前，如 `an easy-to-guess password`。",
        },
        {
            "term": "pet",
            "ipa": "/pet/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "an animal kept at home for pleasure and company",
                            "zh": "宠物",
                            "ex_en": "Many families keep a dog or a cat as a pet.",
                            "ex_zh": "许多家庭养狗或猫作为宠物。",
                        }
                    ],
                    "countability": "可数；pet → pets",
                }
            ],
            "phrases": [
                ("keep a pet", "养宠物", "Keeping a pet teaches children responsibility.", "养宠物能培养孩子的责任感。"),
            ],
            "word_family": ["pet shop（宠物店）；pet name（爱称/昵称）。"],
            "memory_tip": "固定搭配动词用 keep：`keep a pet`（养宠物）。",
        },
        {
            "term": "address",
            "ipa": "/əˈdres/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "the details of the place where someone lives or works, or an email location",
                            "zh": "地址；住址；邮箱地址",
                            "ex_en": "Do not post your home address on social media.",
                            "ex_zh": "不要在社交媒体上发布你的家庭住址。",
                        }
                    ],
                    "countability": "可数；address → addresses（以 s 结尾加 -es）",
                }
            ],
            "phrases": [
                ("email address", "电子邮箱地址", "Please write down your email address clearly.", "请把你的电子邮箱地址写清楚。"),
                ("home address", "家庭住址", "Keep your home address private online.", "在网上对你的家庭住址保密。"),
            ],
            "word_family": ["double d + double s：ad-dress；复数 addresses。"],
            "memory_tip": "拼写注意双写：两个 d 两个 s（address）；读音重音常在第二音节 /əˈdres/。",
        },
        {
            "term": "once",
            "ipa": "/wʌns/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 连词 conjunction",
                    "senses": [
                        {
                            "en": "as soon as; from the moment when",
                            "zh": "一旦；一……就……",
                            "ex_en": "Once you post a photo online, it is hard to take it back.",
                            "ex_zh": "一旦你把照片发到网上，就很难撤回了。",
                        }
                    ],
                },
                {
                    "heading": "2. 副词 adverb",
                    "senses": [
                        {
                            "en": "one time only; at some time in the past",
                            "zh": "一次；曾经",
                            "ex_en": "We have a class meeting once a week.",
                            "ex_zh": "我们每周开一次班会。",
                        }
                    ],
                },
            ],
            "phrases": [
                ("at once", "立刻；马上", "If you see a fire, call for help at once.", "如果看到着火，立刻呼救。"),
                ("once a week", "每周一次", "I clean my bedroom once a week.", "我每周打扫一次卧室。"),
                ("once upon a time", "从前", "Once upon a time, there lived a wise king.", "从前，有一位英明的国王。"),
            ],
            "word_family": ["twice（两次）；three times（三次）。"],
            "memory_tip": "在复合句句首常作连词“一旦”，类似 `if / as soon as`，遵循“主将从现”。",
        },
        {
            "term": "regret",
            "ipa": "/rɪˈɡret/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "1. 动词 verb",
                    "senses": [
                        {
                            "en": "to feel sorry or disappointed about something you did or failed to do",
                            "zh": "懊悔；后悔；遗憾",
                            "ex_en": "Think carefully so you won't regret posting it later.",
                            "ex_zh": "仔细思考，这样以后才不会后悔发出去。",
                        }
                    ],
                    "verb_type": "及物动词；regret doing sth（后悔做过）/ regret to do sth（遗憾要去做）",
                    "forms": "regret — regretted — regretted（双写 t）",
                },
                {
                    "heading": "2. 名词 noun（不可数/可数名词）",
                    "senses": [
                        {
                            "en": "a feeling of sadness or disappointment over a mistake or loss",
                            "zh": "懊悔；遗憾",
                            "ex_en": "She left with no regrets.",
                            "ex_zh": "她毫无遗憾地离开了。",
                        }
                    ],
                },
            ],
            "phrases": [
                ("regret doing sth", "后悔做了某事", "I regret saying those impolite words to him.", "我后悔对他说了那些不礼貌的话。"),
                ("regret to tell sb", "遗憾地告诉某人", "I regret to tell you that the flight is delayed.", "我很遗憾地通知你航班延误了。"),
            ],
            "word_family": ["regretful（形容词，后悔的；遗憾的）。"],
            "memory_tip": "高频辨析（同 remember/forget）：`regret doing` 后悔做过，`regret to say/tell` 遗憾地将要说。",
        },
        {
            "term": "lastly",
            "ipa": "/ˈlɑːstli/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "副词 adverb",
                    "senses": [
                        {
                            "en": "used to introduce the final point or item in a list",
                            "zh": "最后（一点）",
                            "ex_en": "Lastly, never meet an online stranger alone.",
                            "ex_zh": "最后一点，千万不要单独见网友。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("firstly ..., secondly ..., lastly ...", "第一……，第二……，最后……", "Firstly, stay calm; lastly, ask for help.", "首先保持冷静；最后寻求帮助。"),
            ],
            "word_family": ["last（最后的）；finally（最后）；firstly（首先）。"],
            "memory_tip": "写作列举要点收尾词：`lastly` = `finally` = `last but not least`。",
        },
        {
            "term": "private",
            "ipa": "/ˈpraɪvət/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "形容词 adjective",
                    "senses": [
                        {
                            "en": "belonging to or for one person or group only; not to be shared with everyone",
                            "zh": "私密的；私下的；私人的",
                            "ex_en": "Keep your phone number and address private.",
                            "ex_zh": "请将你的电话号码和住址保密。",
                        }
                    ],
                    "comparison": "more private；most private",
                    "antonyms": "public（公共的；公开的）",
                }
            ],
            "phrases": [
                ("private information", "私人信息", "Do not share private information with strangers.", "不要与陌生人分享私人信息。"),
                ("in private", "私下地", "The teacher talked to him in private.", "老师私下和他谈了话。"),
            ],
            "word_family": ["privately（副词，私下地）；privacy（名词，隐私）；public（反义词，公开的）。"],
            "memory_tip": "与 Unit 7 的 `public`（公共的）成对反义记忆；`in private`（私下）vs `in public`（公开）。",
        },
        {
            "term": "purpose",
            "ipa": "/ˈpɜːpəs/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "pos": [
                {
                    "heading": "名词 noun（可数名词）",
                    "senses": [
                        {
                            "en": "the reason why something is done or exists; aim",
                            "zh": "目的；意图",
                            "ex_en": "What is the purpose of this survey?",
                            "ex_zh": "这项调查的目的是什么？",
                        }
                    ],
                    "countability": "可数；purpose → purposes",
                }
            ],
            "phrases": [
                ("the purpose of", "……的目的", "The purpose of the talk is to improve communication skills.", "这次讲座的目的是提高沟通技巧。"),
                ("on purpose", "故意地", "He didn't break the cup on purpose.", "他不是故意打破杯子的。"),
            ],
            "word_family": ["goal / aim（近义词，目标）。"],
            "memory_tip": "中考高频介词短语：`on purpose`（故意地），反义为 `by accident`（偶然地）。",
        },
        # Standalone exam phrases for Unit 8
        {
            "term": "make up (with sb)",
            "ipa": "/meɪk ʌp/",
            "stars": 5,
            "section": "Section A Part 2",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "短语动词 phrasal verb",
                    "senses": [
                        {
                            "en": "to become friendly with someone again after an argument",
                            "zh": "与某人和解；言归于好",
                            "ex_en": "They argued yesterday, but they made up today.",
                            "ex_zh": "他们昨天吵架了，但今天和好了。",
                        }
                    ],
                    "notes": ["中考还常考 `make up` 的另外两个义项：“编造（故事/借口）”与“组成；构成”。"],
                }
            ],
            "phrases": [
                ("make up with sb", "与某人言归于好", "Talk face to face to make up with your friend.", "面对面交流来和你的朋友和好。"),
            ],
            "word_family": ["make（made — made）；make up a story（编故事）。"],
            "memory_tip": "初中必考一词多义短语：`make up` = 和解 / 编造 / 构成。",
        },
        {
            "term": "take place",
            "ipa": "/teɪk pleɪs/",
            "stars": 5,
            "section": "Section B Part 2",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "to happen, especially after being planned or arranged",
                            "zh": "发生；举行",
                            "ex_en": "The school music festival will take place next Friday.",
                            "ex_zh": "学校音乐节将于下周五举行。",
                        }
                    ],
                    "notes": ["`take place` 无被动语态，多指有计划、有组织的“发生/举行”；意外发生用 `happen`。"],
                }
            ],
            "phrases": [
                ("take place", "发生；举行", "Great changes have taken place in our town.", "我们镇上发生了巨大的变化。"),
            ],
            "word_family": ["take — took — taken；happen（近义词，偶然发生，均无被动语态）。"],
            "memory_tip": "易错点：`take place` 与 `happen` 一样，绝不能用于被动语态（不能说 was taken place）。",
        },
        {
            "term": "allow sb to do sth",
            "ipa": "/əˈlaʊ ˈsʌmbədi tə duː ˈsʌmθɪŋ/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定搭配 pattern",
                    "senses": [
                        {
                            "en": "to let someone do something; to give permission",
                            "zh": "允许某人做某事",
                            "ex_en": "My parents do not allow me to stay out too late.",
                            "ex_zh": "我父母不允许我在外面待得太晚。",
                        }
                    ],
                    "notes": ["注意两种句型：`allow sb to do sth`（允许某人做某事）与 `allow doing sth`（允许做某事，无 sb 时用动名词）。"],
                }
            ],
            "phrases": [
                ("allow sb to do sth", "允许某人做某事", "Our school doesn't allow students to bring mobile phones.", "我们学校不允许学生带手机。"),
            ],
            "word_family": ["allow（动词，允许）；be allowed to do sth（被允许做某事）。"],
            "memory_tip": "口诀：`allow sb to do`（有人用不定式），`allow doing`（无人用动名词）。",
        },
        {
            "term": "avoid doing sth",
            "ipa": "/əˈvɔɪd ˈduːɪŋ ˈsʌmθɪŋ/",
            "stars": 5,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定搭配 pattern",
                    "senses": [
                        {
                            "en": "to keep away from doing something bad or unwanted",
                            "zh": "避免做某事",
                            "ex_en": "To stay safe, avoid sharing personal information online.",
                            "ex_zh": "为了保持安全，避免在网上分享个人信息。",
                        }
                    ],
                    "notes": ["`avoid` 后只能接名词或动名词（doing），绝对不能接不定式 `to do`。"],
                }
            ],
            "phrases": [
                ("avoid doing sth", "避免做某事", "Try to avoid making the same mistake.", "尽量避免犯同样的错误。"),
            ],
            "word_family": ["avoid（动词，避免，avoided — avoided）。"],
            "memory_tip": "中考只接 doing 不接 to do 的高频动词：`avoid / enjoy / finish / mind / practise + doing`。",
        },
        {
            "term": "be aware of",
            "ipa": "/biː əˈweər ɒv/",
            "stars": 4,
            "section": "Project & Reading Plus",
            "is_phrase_entry": True,
            "pos": [
                {
                    "heading": "固定短语 phrase",
                    "senses": [
                        {
                            "en": "knowing about or noticing a situation or fact",
                            "zh": "意识到；知道；察觉到",
                            "ex_en": "Teenagers should be aware of online risks.",
                            "ex_zh": "青少年应当意识到网络风险。",
                        }
                    ],
                }
            ],
            "phrases": [
                ("be aware of", "意识到；知道", "Are you aware of the importance of privacy?", "你意识到隐私的重要性了吗？"),
            ],
            "word_family": ["aware（形容词，意识到的）；unaware（反义词，未察觉的）。"],
            "memory_tip": "固定搭配 `be aware of + 名词/代词` = `realize + 宾语`。",
        },
    ],
}
