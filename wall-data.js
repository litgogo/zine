/* =========================================================================
 *  检索墙数据 —— 全站唯一数据源（Single Source of Truth）
 *
 *  2026-09-11 抽出为独立数据文件；2026-11 删掉重复的 archive.html，
 *  现在只有 index.html 使用这份数据。
 *
 *  新增一期收听：只在下面 WALL 数组顶部加一行即可，两页同时生效。
 *  字段：date(YYYY.MM.DD) / show(一档节目,只存基名) / title(单集)
 *        ep(期号,可空) / duration(时:分:秒,可空) / guest(嘉宾短名,可空)
 *        link(落地页,可空) / status: zine 已转 zine · pending 待筛选
 *                              transcript 逐字稿 · saved 仅收藏
 *        star: true = 特藏 · style: 'cornell' = 康奈尔笔记风格标签
 *  书目封面：BOOK_COVER 按节目名给封面路径（有图加，无图自动用素净书封占位）
 * ========================================================================= */

var STYLE_LABEL = { cornell: '康奈尔笔记' };

var WALL = [
{"date": "2026.11.10", "show": "知行小酒馆", "guest": "少楠 × 雨白", "title": "答案越来越容易，焦虑一点没少", "ep": "E257", "duration": "1:15:00", "status": "zine", "link": "zines/20261110-zhixingxiaofang-e257-xinxijiaolv.html", "eid": "zhixing-e257-xinxijiaolv", "quiet": "quiet/20261110-zhixingxiaofang-e257-xinxijiaolv/index.html", "quiet_label": "QuietCast"},
{"date": "2026.11.07", "show": "声东击西", "guest": "欧阳艳琴 × 徐涛", "title": "珍贵的普通人：当教育不再保证改变命运", "ep": "#409", "duration": "2:13:00", "status": "zine", "link": "zines/20261107-shengdong-ouyangyanqin-e409.html", "quiet": "quiet/20261107-shengdong-ouyangyanqin-e409/index.html", "quiet_label": "QuietCast", "eid": "shengdong-e409-ouyang"},
{"date": "2026.08.08", "show": "出逃在即", "guest": "小意", "title": "友情是一段没有绑架的爱", "duration": "", "status": "zine", "link": "zines/20260808-chujiu-xiaoyi.html", "eid": "chujiu-xiaoyi"},
{"date": "2026.10.28", "show": "知行小酒馆", "guest": "雨白 × 温义飞 × 杨天楠", "title": "从「大结果」到「大红果」：你还相信越努力越幸运吗", "ep": "E255", "duration": "1:09:27", "status": "zine", "link": "zines/20261028-zhixingxiaofang-e255.html", "quiet": "quiet/20261028-zhixingxiaofang-e255/index.html", "quiet_label": "QuietCast", "eid": "zhixing-e255-dahongguo"},
{"date": "2026.10.25", "show": "Coffee Plus", "guest": "Yujia × 李金龙", "title": "比赛没赢有什么关系，在内蒙古做好咖啡也很了不起", "ep": "#117", "duration": "1:29:34", "status": "zine", "link": "zines/20261025-coffeeplus-lijinlong.html", "eid": "coffeeplus-lijinlong"},
{"date": "2026.10.23", "show": "半拿铁", "guest": "刘飞 × 潇磊", "title": "互联网视频平台混战：从后舍男生到漫长的季节", "ep": "No.204", "duration": "2:27:58", "status": "zine", "link": "zines/20261024-bannatie-videoplatform.html", "eid": "bannatie-videoplatform"},
{"date": "2026.10.22", "show": "半拿铁", "guest": "刘飞 × 潇磊", "title": "O2O 与共享经济：属于单车、充电宝、上门美甲和按摩的魔幻撒钱年代", "ep": "No.218", "duration": "3:35:21", "status": "zine", "link": "zines/20261022-bannatie-o2o.html", "eid": "bannatie-o2o"},
{"date": "2026.10.22", "show": "Coffee Plus", "guest": "Niki、Christian、Moon、Peter、Jerry、Milly 六位伙伴", "title": "星巴克，怎么会一切与咖啡无关", "ep": "#115", "duration": "1:36:19", "status": "zine", "link": "zines/20261022-coffeeplus-starbucks.html", "eid": "coffeeplus-starbucks"},
{"date":"2026.10.16","show":"展开讲讲","guest":"洞姐、康堤、王老师","title":"我已经不再是我，而你却依然是你","ep":"十月广播电视报","duration":"2:27:00","status":"zine","link":"zines/20261016-zhankai-shanyue-dianshibao.html","eid":"zhankai-shanyue-dianshibao"},
{"date":"2026.10.15","show":"知行小酒馆","guest":"雨白 × Arthur","title":"从时间管理到爱你老己：我们如何停止和自己较劲？","ep":"E236","duration":"1:33:00","status":"zine","link":"zines/20261015-zhixing-e236.html","eid":"zhixing-e236","deep":"zines/20261015-zhixing-e236-cornell.html","deep_style":"cornell"},
{"date":"2026.10.11","show":"童漠男","guest":"童漠男","title":"寻找王医生：每个人都在寻找自己的北下关","duration":"1:50:00","status":"zine","link":"zines/20261011-tongmonan-xunzhaowangyisheng.html","eid":"tongmonan-xunzhaowangyisheng"},
{"date":"2026.10.09","show":"教育在场","guest":"成庆","title":"对谈成庆：做父母为什么这么难？","duration":"1:51:00","status":"zine","link":"zines/20261009-jiaoyuzaichang-zuofumu.html","quiet":"quiet/20261001-jiaoyuzaichang-chengqing/index.html","eid":"jiaoyuzaichang-zuofumu"},
{"date":"2026.09.30","show":"陈果的播客｜好的，生活","guest":"陈果","title":"S1E5 人在社会化的过程中，如何成为更好的自己","ep":"S1E5","duration":"1:26:02","status":"zine","link":"zines/20260930-chenguo-s1e5-shehuihua.html","eid":"chenguo-s1e5-shehuihua","deep":"zines/20260930-chenguo-s1e5-shehuihua-cornell.html","deep_style":"cornell"},
{"date":"2026.09.29","show":"可能性褶皱","guest":"哈梨","title":"温和而坚定地构建个人边界，是成年人的必修课","ep":"18","duration":"0:55:00","status":"zine","link":"zines/20260929-kenengxingzhezhou-bianjie.html","eid":"kenengxingzhezhou-bianjie","deep":"zines/20260929-kenengxingzhezhou-bianjie-cornell.html","deep_style":"cornell"},
{"date":"2026.09.14","show":"西西弗高速","title":"一个人要消化多少信息，才能成为一个社会人？","ep":"#30","duration":"1:51:00","status":"zine","link":"zines/20260914-xixifei-e30.html","eid":"xixifei-e30","deep":"zines/20260914-xixifei-e30-cornell.html","deep_style":"cornell"},
{"date":"2026.09.11","show":"自习室 STUDY ROOM","guest":"Casey Means","title":"好能量：把细胞作为方法","ep":"105","duration":"1:19:00","status":"zine","link":"zines/20260911-zixishi-105-hao-nengliang.html","eid":"zixishi-105-hao-nengliang","deep":"zines/20260911-zixishi-105-hao-nengliang-cornell.html","deep_style":"cornell"},
{"date":"2026.09.08","show":"岩中花述","guest":"庆山","title":"从前要如我所愿，现在接受如其所是","ep":"S9E8","duration":"1:55:00","status":"zine","link":"zines/20260908-yanzhonghuashu-qingshan.html","eid":"yanzhonghuashu-qingshan"},
{"date":"2026.09.07","show":"长谈","guest":"程乐松","title":"让我换个说法：活得哲学一点","ep":"Ep64","duration":"2:55:25","status":"zine","link":"zines/20260907-changtan-chenglesong.html","eid":"changtan-chenglesong"},
{"date":"2026.09.05","show":"Coffee Plus","guest":"郭晓妍","title":"谁说是「老登的灯」？重新认识虹吸咖啡","ep":"#114","duration":"1:36:00","status":"zine","link":"zines/20260905-coffeeplus-hongxi.html","eid":"coffeeplus-hongxi"},
{"date":"2026.09.04","show":"知本论","guest":"程乐松","title":"过度追求人生确定性，是个陷阱","ep":"vol.170","duration":"1:06:00","status":"zine","link":"zines/20260904-zhibenlun-liubai.html","eid":"zhibenlun-liubai"},
{"date":"2026.09.01","show":"无人知晓","guest":"孟岩","title":"我们从未看见彼此","ep":"E46","duration":"1:15:47","status":"zine","link":"zines/20260901-wurenzhixiao-weicengkanjian.html","star":true,"eid":"wurenzhixiao-weicengkanjian"},
{"date":"2026.08.19","show":"自习室 STUDY ROOM","guest":"花卷 × 自习室","title":"影响力｜用七条法则拿捏人性","duration":"1:25:25","status":"zine","link":"zines/20260819-yingxiangli-qitiao.html","quiet":"quiet/20260819-yingxiangli-qitiao/index.html","quiet_label":"QuietCast","revision":2,"eid":"yingxiangli-qitiao"},
{"date":"2026.08.14","show":"新生PLUS","guest":"蔡康永 × 詹青云","title":"蔡康永×詹青云：40岁找到的是原则，而不是答案","status":"zine","link":"zines/20260814-newplus-principle.html","eid":"newplus-principle"},
{"date":"2026.08.14","show":"出逃在即","guest":"出逃studio","title":"为什么你很难找到 deeptalk 的人","status":"zine","link":"zines/20260814-chutao-deeptalk.html","eid":"chutao-deeptalk"},
{"date":"2026.08.12","show":"展开讲讲","guest":"洞姐 / 康堤 / 王老师","title":"只要你学得足够慢","ep":"第100期","status":"zine","link":"zines/20260812-zhankai-100.html","eid":"zhankai-100"},
{"date":"2026.08.06","show":"声东击西","guest":"贾扬清 × 徐涛","title":"从「AI 已死」到「AI 颠覆世界」","ep":"#399(十周年)","status":"zine","link":"zines/20260806-shengdong-jia-yangqing.html","eid":"shengdong-jia-yangqing"},
{"date":"2026.07.30","show":"新世相","guest":"金靖","title":"活下来，然后为彼此鼓掌","duration":"0:26:14","status":"zine","link":"zines/20260730-xinshixiang-jinjing.html","eid":"xinshixiang-jinjing"},
{"date":"2026.07.14","show":"西西弗高速","guest":"女性与叙事","title":"谁在讲述，又为了什么而讲述？","ep":"No.28","status":"zine","link":"zines/20260714-xixifei-nvxing-xushi.html","eid":"xixifei-nvxing-xushi"},
{"date":"2026.07.08","show":"鲁豫慢谈","guest":"姜思达 × 鲁豫","title":"两个高敏感文艺青年","status":"zine","link":"zines/20260708-luyu-jiangsida.html","eid":"luyu-jiangsida"},
{"date":"2026.07.07","show":"Coffee Plus","guest":"Lema","title":"眼看它起朱楼","ep":"#110","duration":"1:38:59","status":"zine","link":"zines/20260707-seesaw-lema.html","eid":"seesaw-lema"},
{"date":"2026.07.06","show":"半拿铁","guest":"热点观察","title":"热点慢点喝","ep":"No.41","status":"zine","link":"zines/20260706-bannatie.html","eid":"bannatie"},
{"date":"2026.06.11","show":"鲁豫慢谈","guest":"张泉灵 × 鲁豫","title":"AI 时代，人往哪放？","status":"zine","link":"zines/20260611-luyu-zhangquanling.html","eid":"luyu-zhangquanling"},
{"date":"2026.06.09","show":"西西弗高速","guest":"J / 康","title":"致命剂量","ep":"#27","status":"zine","link":"zines/20260609-xixifei-jiliang.html","eid":"xixifei-jiliang"},
{"date":"2026.06.03","show":"Coffee Plus","guest":"老王","title":"不卖只送的手冲哲学","status":"zine","link":"zines/20260603-coffeeplus-wang.html","eid":"coffeeplus-wang"},
{"date":"2026.05.02","show":"鲁豫慢谈","guest":"罗翔","title":"在命运的剧本揭晓前尽力扮演好自己的角色","status":"zine","link":"zines/20260502-luyu-luoxiang.html","eid":"luyu-luoxiang"},
{"date":"2026.04.28","show":"张小珺商业访谈录","guest":"谢赛宁","title":"世界模型与人生梯度","ep":"#133","status":"zine","link":"zines/20260428-xiesaining.html","eid":"xiesaining"},
{"date":"2026.04.18","show":"西西弗高速","guest":"李清照 / 丁玲 / 萧红","title":"女性心灵史","ep":"#25","status":"zine","link":"zines/20260418-xixifei-nvxing.html","eid":"xixifei-nvxing"},
{"date":"2026.04.14","show":"声东击西","guest":"Junyu / Justin","title":"Vibe Coding 与龙虾","ep":"#384","status":"zine","link":"zines/20260414-shengdong-xi-vibe.html","eid":"shengdong-xi-vibe"},
{"date":"2026.04.13","show":"知行小酒馆","guest":"施展","title":"宏大叙事与个人命运","ep":"E231","status":"zine","link":"zines/20260413-zhixing-zhanshi.html","eid":"zhixing-zhanshi"},
{"date":"2026.03.20","show":"无人知晓","guest":"李继刚","title":"人何以自处","ep":"E45","duration":"3:26:38","status":"zine","link":"zines/20260320-wurenzhixiao-lijigang.html","quiet":"quiet/20260320-wurenzhixiao-lijigang/index.html","quiet_label":"QuietCast","eid":"wurenzhixiao-lijigang"},
{"date":"2026.03.18","show":"你，静不下来","guest":"车璐 × 李静 × 养鸡","title":"稳住身体，就是稳住你人生的底盘","duration":"1:00:21","status":"zine","link":"zines/20260318-jingbuxialai-chelu.html","eid":"jingbuxialai-chelu"},
{"date":"2026.11.11","show":"健康静距离","guest":"李静 × 郁琦 金鸿雁 白辰 姚宁 杨立春","title":"女性被忽视的十年健康盲区","ep":"","duration":"3:12:00","status":"zine","link":"zines/20261111-jiankangjingjuli-weijuejingqi.html","eid":"jiankang-weijuejingqi"},
{"date":"2026.11.18","show":"面基","guest":"江岳 × 老钱","title":"咱们 80 后：一个代际与中国追赶的 40 年","ep":"","duration":"1:45:00","status":"zine","link":"zines/20261118-mianji-80s-daiji.html","eid":"mianji-80s"},{"date": "2026.11.19", "show": "言外之意", "guest": "窦文涛 × 许子东", "title": "大时代的小注解", "ep": "", "duration": "2:12:13", "status": "zine", "link": "quiet/20261119-yanwai-ziranguang-xuzidong/index.html", "quiet": "quiet/20261119-yanwai-ziranguang-xuzidong/index.html", "quiet_label": "QuietCast", "eid": "ziranguang-xu"},{"date": "2026.11.30", "show": "起朱楼宴宾客", "guest": "石磊 × 敏姐 × 翁放", "title": "财富的本质：拥有减去欲望", "ep": "162", "duration": "1:37:14", "status": "zine", "link": "zines/20261130-qizhulou-162-caifu.html", "eid": "qizhulou-162"},{"date": "2026.12.01", "show": "知行小酒馆", "guest": "郭凯 × 大卫翁", "title": "经济已经好起来了吗", "ep": "256", "duration": "1:01:52", "status": "zine", "link": "zines/20261201-zhixing-e256-guokai.html", "eid": "zhixing-e256-guokai"},{"date": "2026.12.02", "show": "健康静距离", "guest": "于康 × 姚宁", "title": "肌肉竟是抗衰器官", "ep": "", "duration": "0:58:01", "status": "zine", "link": "zines/20261202-jiankang-cunjirou.html", "eid": "jiankang-cunjirou"},{"date": "2026.12.02", "show": "知行小酒馆", "guest": "阿宇 · 木木 · 小白 · Daisy · 俊彦", "title": "这个东西我真的好想要", "ep": "258", "duration": "2:02:57", "status": "zine", "link": "zines/20261202-zhixing-e258-gushi.html", "eid": "zhixing-e258-gushi"}
]

var BOOK_COVER = {
  "健康静距离": "covers/20261202-jiankang-cunjirou.jpg",
  "起朱楼宴宾客": "covers/20261130-qizhulou-162-caifu.jpg",
  "言外之意": "covers/20261119-yanwai-ziranguang-xuzidong.jpg",
  "面基": "covers/20261118-mianji-80s-daiji.jpg",
  "长谈": "covers/logo-changtan-xhs.jpg",
  "无人知晓": "covers/logo-wurenzhixiao-xhs.jpg",
  "自习室 STUDY ROOM": "covers/logo-zixishi-xhs.jpg",
  "声东击西": "covers/logo-shengdong-jixi-xhs.jpg",
  "新世相": "covers/logo-xinshixiang-xhs.jpg",
  "你，静不下来": "covers/logo-nijingbuxialai-xhs.jpg",
  "知行小酒馆": "covers/logo-zhixing-xiaojiuguan-xhs.jpg",
  "半拿铁": "covers/logo-bannatie-xhs.jpg",
  "展开讲讲": "covers/logo-zhankai-jiangjiang-xhs.jpg",
  "西西弗高速": "covers/logo-xixifu-gaosu-xhs.jpg",
  "Coffee Plus": "covers/logo-coffeeplus-xhs.jpg",
  "张小珺商业访谈录": "covers/logo-zhangxiaojun-xhs.jpg",
  "知本论": "covers/logo-zhibenlun-xhs.jpg",
  "岩中花述": "covers/logo-yanzhonghuashu-xhs.png",
  "可能性褶皱": "covers/logo-kenengxingzhezhou-xhs.png",
  "陈果的播客｜好的，生活": "covers/logo-chenguo-xhs.jpg",
  "教育在场": "covers/logo-jiaoyuzaichang-xhs.jpg",
  "童漠男": "covers/20261011-tongmonan-xunzhaowangyisheng.jpg",
  "新生PLUS": "covers/logo-xinshengplus.jpg",
  "出逃在即": "covers/logo-chutaozaiji.jpg",
  "鲁豫慢谈": "covers/logo-luyumantan.jpg"
};

var STATUS_LABEL = { zine:"已转zine", pending:"待筛选", transcript:"逐字稿", saved:"仅收藏" };
var STATUS_CLASS = { zine:"st-zine", pending:"st-pending", transcript:"st-transcript", saved:"st-saved" };
