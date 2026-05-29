#!/usr/local/bin/perl

###新規登録専用CGI

# 作業用ディレクトリ
$PCMOJPATH='/home/homepage/public_html/m';

##新型スーパードメイン
#テスト環境ＣＧＩルート
#$PCSSL_10 = 'http://anetm.com/test/m';	#ＳＳＬ
#$PCSSL_20 = 'http://anetm.com/test/m';	#通常


#本番環境ＣＧＩルート
$PCSSL_10 = 'http://anetm.com/m';	#ＳＳＬ
$PCSSL_20 = 'http://anetm.com/m';	#通常



require "$PCMOJPATH/SUB/SUB.CGI";

#メール設定
#$sendmail = '/usr/lib/sendmail';
$sendmail = '/usr/sbin/sendmail';
#日本語
#日本語
require "jcode.pl";
require 'UTIL.PL';

require "$PCMOJPATH/head01.cgi";
CAL_HEAD01();

	print "Content-type: text/html\n\n";

	if ($ps eq 'index.htm'){

		print "<html>\n";
		print "<head>\n";
		print "<title>バーチャルコネクション：モバイル</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ivcon.gif></center><br>\n";
		print "図書券2000円分が狙って当たる！（毎月5名様）<br>\n";
		print "今なら商品券5000円分も抽選で当たる！（今回5名様）<br>\n";
		print "<a href=\"mailto:mri\@anetm.com?subject=VCON&body=$age\">1.応募登録(無料)</a><br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=igp.htm\">2.GPって何?</a><br>\n";
		print "<br>\n";
		print "<hr>\n";
		print "・ﾂｸﾙ君のｹﾞｰﾑ（懸賞付）<br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=isodate.htm\">4.育てｹﾞｰﾑ</a><br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=ikakekko.htm\">5.かけっこ！</a><br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=ibingo.htm\">6.ﾒｰﾙでﾋﾞﾝｺﾞ！</a><br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=iquiz.htm\">7.ｶﾙﾄｸｲｽﾞ！</a><br>\n";
		print "<hr>\n";
		print "<a href=\"mri.cgi?age=$age&ps=irole.htm\">ﾙｰﾙ</a><br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=isyohinget.htm\">賞品の獲得の仕方</a><br>\n";
		print "<br>\n";
		print "<br>\n";
		##print "<a href=\"mri.cgi?age=$age&ps=igprank.htm\">前月のランキング</a><br>\n";
		print "<a href=\"mailto:mri\@anetm.com?subject=VCON&body=$age\">ﾛｸﾞｲﾝﾍﾟｰｼﾞ取得</a><br>\n";
		print "<br>\n";
		print "<hr>\n";
		print "主催：<a href=mri.cgi?age=$age&ps=ioffice.htm>アイネットマコト</a>\n";
		print "</body>\n";
		print "</html>\n";

	}elsif ($ps eq 'ibingo.htm'){


		print "<html>\n";
		print "<head>\n";
		print "<title>バーチャルコネクション</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ivcon.gif></center><br>\n";
		print "ツクル君のメールでビンゴ！<br><br>\n";
		print "\n";
		print "チャレンジ<br>\n";
		print "ビンゴラインを揃えて  高額ＧＰを手に入れよう！<br>\n";
		print "手に入れたＧＰは蓄積されていき、月間ランキングで賞品が当たる！<br>\n";
		print "重複当選もありありの、まさにバトル！狙える懸賞の王道を目指してます！！<br><br>\n";
		print "<br>\n";
		print "５×５の２５マスのカード<br>\n";
		print "１～２５までのユニークな数字が描かれています。<br>\n";
		print "番号の配置はお好みで決めることが出来ます。<br>\n";
		print "１～２５までのユニークな数字を１５回抽選します。<br>\n";
		print "一日で完結しますので、毎日お遊びいただけます。<br>\n";
		print "それでは、健闘を祈っています！<br>\n";
		print "<a href=\"mailto:mri\@anetm.com?subject=VCON&body=$age\">ﾋﾞﾝｺﾞｶｰﾄﾞ設定ﾍﾟｰｼﾞ取得(無料)</a><br>\n";
		print "<br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";

	}elsif ($ps eq 'igp.htm'){

		print "<html>\n";
		print "<head>\n";
		print "<title>バーチャルコネクション</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ivcon.gif></center><br>\n";
		print "ＧＰ<br><br>\n";
		print "<img src=\"images/gp.gif\" alt=\"ＧＰってなんじゃぁ？\" width=\"100\" border=\"0\">\n";
		print "ＧＰとは、グローバルポイントの略称で、バーチャルコネクションで使用する通貨の単位です。<br>\n";
		print "<br>\n";
		print "ＧＰは、バーチャルコネクションのサービスを利用する事で増減していきます。<br>\n";
		print "<br>\n";
		print "ＧＰを獲得して、月間ＧＰランキングで賞品が当たります。（月間で獲得したＧＰによるランキングです）<br>\n";
		print "<br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";

	}elsif ($ps eq 'ikakekko.htm'){

		print "<html>\n";
		print "<head>\n";
		print "<title>バーチャルコネクション</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ivcon.gif></center><br>\n";
		print "ツクル君のかけっこ！<br><br>\n";
		print "\n";
		print "チャレンジ<br>\n";
		print "レースで、1位のツクル君当てて  高額ＧＰを手に入れよう！<br>\n";
		print "手に入れたＧＰは蓄積されていき、月間ランキングで賞品が当たる！<br>\n";
		print "重複当選もありありの、まさにバトル！狙える懸賞の王道を目指してます！！<br>\n";
		print "<br><br>\n";
		print "<a href=\"mailto:mri\@anetm.com?subject=VCON&body=$age\">かけっこ設定ﾍﾟｰｼﾞ取得(無料)</a><br>\n";
		print "\n";
		print " \n";
		print "<a href=\"mri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";

	}elsif ($ps eq 'ilogin.htm'){

		print "<html>\n";
		print "<head>\n";
		print "<title>バーチャルコネクション</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ivcon.gif></center><br>\n";
		print "ユーザールームへログインします\n";
		print "\n";
		print "<form action=../m.cgi method=POST name=Form>\n";
		print " <input type=\"hidden\" name=AC value=\"\" >\n";
		print " <input type=\"hidden\" name=SC value=\"ISD_MEMBLOGINCHK\" >\n";
		print " <input type=\"hidden\" name=\"z\" value=\"no\" >\n";
		print "メールアドレス\n";
		print "<br>\n";
		print "<input type=\"text\" name=\"EMAIL\" value=\"\@docomo.ne.jp\" size=\"24\" istyle=\"3\">\n";
		print "<br>\n";
		print "パスワード\n";
		print "<br>\n";
		print "<input type=\"password\" name=\"PASS\" size=\"16\" maxlength=\"8\">\n";
		print "<br>\n";
		print "<center>\n";
		print "<input type=\"submit\" name=\"Submitm\" value=\"ログイン\" >\n";
		print "<input type=\"reset\" name=\"reset\" value=\"やり直し\">\n";
		print "</center>\n";
		print "</form>\n";
		print " \n";
		print "<a href=\"mri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";

	}elsif ($ps eq 'ioffice.htm'){

		print "<html>\n";
		print "<head>\n";
		print "<title>バーチャルコネクション</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ivcon.gif></center><br>\n";
		print "会社概要<br><br>\n";
		print "アイネットマコト\n";
		print "<br>\n";
		print "所在地：〒847-0042 佐賀県唐津市魚屋町2016エクセルACビル<br>\n";
		print "<br>\n";
		print "レンタルサーバーサービス。IT関連システム開発。コンサルティング。<br>\n";
		print "アクティブターゲットメール広告<br>\n";
		print "<br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";

	}elsif ($ps eq 'iquiz.htm'){

		print "<html>\n";
		print "<head>\n";
		print "<title>バーチャルコネクション</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ivcon.gif></center><br>\n";
		print "ツクル君のカルトクイズ！<br><br>\n";
		print "\n";
		print "チャレンジ<br>\n";
		print "ツクル君からの問題を解いて  高額ＧＰを手に入れよう！<br>\n";
		print "手に入れたＧＰは蓄積されていき、月間ランキングで賞品が当たる！<br>\n";
		print "重複当選もありありの、まさにバトル！狙える懸賞の王道を目指してます！！<br>\n";
		print "<br><br>\n";
		print "<a href=\"mailto:mri\@anetm.com?subject=VCON&body=$age\">ｸｲｽﾞ回答ﾍﾟｰｼﾞ取得(無料)</a><br>\n";
		print "\n";
		print " \n";
		print "<a href=\"mri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";

	}elsif ($ps eq 'ireg.htm'){

		print "<html>\n";
		print "<head>\n";
		print "<title>バーチャルコネクション</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ivcon.gif></center><br>\n";
		print "ユーザー登録します\n";
		print "\n";
		print "<form action=../m.cgi method=POST name=Form>\n";
		print " <input type=\"hidden\" name=MEMBID value=\"ZZZZZZZZZZ\" >\n";
		print " <input type=\"hidden\" name=AC value=\"\" >\n";
		print " <input type=\"hidden\" name=SC value=\"ISD_NEWMEMBTRKOK\" >\n";
		print " <input type=\"hidden\" name=\"z\" value=\"no\" >\n";
		print "職業\n";
		print "<br>\n";
		print "  <select name=\"SYOKUID\" size=\"1\">\n";
		print "    <option value=\"\">--お選びください--</option>\n";
		print "    <option value=110>会社員</option>\n";
		print "    <option value=120>会社役員</option>\n";
		print "    <option value=130>自営業</option>\n";
		print "    <option value=140>公務員</option>\n";
		print "    <option value=150>ＯＬ</option>\n";
		print "    <option value=160>サービス業</option>\n";
		print "    <option value=170>医師</option>\n";
		print "    <option value=180>看護婦</option>\n";
		print "    <option value=190>女医師</option>\n";
		print "    <option value=200>主婦</option>\n";
		print "    <option value=210>家事手伝い</option>\n";
		print "    <option value=220>フリーター</option>\n";
		print "    <option value=230>学生</option>\n";
		print "    <option value=240>専門学校</option>\n";
		print "    <option value=250>アパレル関連</option>\n";
		print "    <option value=260>福祉関連</option>\n";
		print "    <option value=270>インストラクター</option>\n";
		print "    <option value=280>広告関連</option>\n";
		print "    <option value=290>運送関連</option>\n";
		print "  </select>\n";
		print "<br>\n";
		print "性別\n";
		print " <input type=\"radio\" name=\"SEXID\" value=\"110\" >男 \n";
		print " <input type=\"radio\" name=\"SEXID\" value=\"120\" >女 \n";
		print "<br>\n";
		print "生年月日\n";
		print " <input type=\"text\" name=\"BIRTHDAYNEN\"  maxlength=\"4\" istyle=\"4\">\n";
		print "  <font size=\"2\"> 年</font> <br>\n";
		print "  <select name=\"MONTHID\">\n";
		print "    <option value=1>01</option>\n";
		print "    <option value=2>02</option>\n";
		print "    <option value=3>03</option>\n";
		print "    <option value=4>04</option>\n";
		print "    <option value=5>05</option>\n";
		print "    <option value=6>06</option>\n";
		print "    <option value=7>07</option>\n";
		print "    <option value=8>08</option>\n";
		print "    <option value=9>09</option>\n";
		print "    <option value=10>10</option>\n";
		print "    <option value=11>11</option>\n";
		print "    <option value=12>12</option>\n";
		print "  </select>\n";
		print "  <font size=\"2\"> 月</font> <br>\n";
		print "  <select name=\"DAYID\">\n";
		print "    <option value=1>01</option>\n";
		print "    <option value=2>02</option>\n";
		print "    <option value=3>03</option>\n";
		print "    <option value=4>04</option>\n";
		print "    <option value=5>05</option>\n";
		print "    <option value=6>06</option>\n";
		print "    <option value=7>07</option>\n";
		print "    <option value=8>08</option>\n";
		print "    <option value=9>09</option>\n";
		print "    <option value=10>10</option>\n";
		print "    <option value=11>11</option>\n";
		print "    <option value=12>12</option>\n";
		print "    <option value=13>13</option>\n";
		print "    <option value=14>14</option>\n";
		print "    <option value=15>15</option>\n";
		print "    <option value=16>16</option>\n";
		print "    <option value=17>17</option>\n";
		print "    <option value=18>18</option>\n";
		print "    <option value=19>19</option>\n";
		print "    <option value=20>20</option>\n";
		print "    <option value=21>21</option>\n";
		print "    <option value=22>22</option>\n";
		print "    <option value=23>23</option>\n";
		print "    <option value=24>24</option>\n";
		print "    <option value=25>25</option>\n";
		print "    <option value=26>26</option>\n";
		print "    <option value=27>27</option>\n";
		print "    <option value=28>28</option>\n";
		print "    <option value=29>29</option>\n";
		print "    <option value=30>30</option>\n";
		print "    <option value=31>31</option>\n";
		print "  </select>\n";
		print "  <font size=\"2\">日</font> \n";
		print "\n";
		print "<br>\n";
		print "ハンドル名\n";
		print "<br>\n";
		print "<input type=\"text\" name=\"HNAME\" value=\"\"  istyle=\"1\">\n";
		print "<br>\n";
		print "メールアドレス\n";
		print "<br>\n";
		print "<input type=\"text\" name=\"EMAIL\" value=\"\@docomo.ne.jp\"  istyle=\"3\">\n";
		print "<br>\n";
		print "パスワード\n";
		print "<br>\n";
		print "<input type=\"password\" name=\"PASS\" size=\"16\" maxlength=\"8\">\n";
		print "<br>\n";
		print "<center>\n";
		print "<input type=\"submit\" name=\"Submitm\" value=\"登録\" >\n";
		print "<input type=\"reset\" name=\"reset\" value=\"やり直し\">\n";
		print "</center>\n";
		print "</form>\n";
		print " \n";
		print "<a href=\"mri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";


	}elsif ($ps eq 'irole.htm'){

		print "<html>\n";
		print "<head>\n";
		print "<title>バーチャルコネクション</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ivcon.gif></center><br>\n";
		print "ルール\n";
		print "<br><br>\n";
		print "バーチャルコネクションのサービスをご利用頂いて、たくさんのＧＰを獲得してください。<br>\n";
		print "結果的に、その獲得した月間ＧＰランキングによって、当選者が決まります。<br>\n";
		print "また、不正な行為を行った場合は、その当選の権利等失われますので、ご注意ください。<br>\n";
		print "<br>\n";
		print "快適に、より安全にお楽しみいただくため、お守りください。  <br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";

	}elsif ($ps eq 'isodate.htm'){

		print "<html>\n";
		print "<head>\n";
		print "<title>バーチャルコネクション</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ivcon.gif></center><br>\n";
		print "ツクル君の育てゲーム<br><br>\n";
		print "\n";
		print "チャレンジ<br>\n";
		print "ツクル君を育てて  高額ＧＰを手に入れよう！<br>\n";
		print "手に入れたＧＰは蓄積されていき、月間ランキングで賞品が当たる！<br>\n";
		print "重複当選もありありの、まさにバトル！狙える懸賞の王道を目指してます！！<br>\n";
		print "<br><br>\n";
		print "<a href=\"mailto:mri\@anetm.com?subject=VCON&body=$age\">育てﾍﾟｰｼﾞ取得(無料)</a><br>\n";
		print " \n";
		print "<a href=\"mri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";

	}elsif ($ps eq 'isyohinget.htm'){

		print "<html>\n";
		print "<head>\n";
		print "<title>バーチャルコネクション</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ivcon.gif></center><br>\n";
		print "賞品の獲得の仕方<br><br>\n";
		print "毎月、バーチャルコネクションで獲得した月間のＧＰランキングが発表されます。<br>\n";
		print "<br>\n";
		print "その中で、１位、２位、７位、３３位、７７位の方５名様へ<br>\n";
		print "図書券2000円分を賞品としてプレゼントいたします。<br>\n";
		print "ただし、順位重複の場合は抽選となります。<br>\n";
		print "<br>\n";
		print "<br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=irole.htm\">ゲームでのＧＰの獲得の仕方は、<br>\n";
		print "こちらを参照してください。</a><br>\n";
		print "<br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=igprank.htm\">賞品の当選者へは、当ホームページ上で発表し、<br>\n";
		print "当選されましたお客様へもメールにてご連絡差し上げます。</a> <br>\n";
		print "<br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";

	}else{
		print "<html>\n";
		print "<head>\n";
		print "<title>バーチャルコネクション：モバイル</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ivcon.gif></center><br>\n";
		print "図書券2000円分が狙って当たる！（毎月5名様）<br>\n";
		print "今なら商品券5000円分も抽選で当たる！（今回5名様）<br>\n";
		print "<a href=\"mailto:mri\@anetm.com?subject=VCON&body=$age\">1.応募登録(無料)</a><br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=igp.htm\">2.GPって何?</a><br>\n";
		print "<br>\n";
		print "<hr>\n";
		print "・ﾂｸﾙ君のｹﾞｰﾑ（懸賞付）<br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=isodate.htm\">4.育てｹﾞｰﾑ</a><br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=ikakekko.htm\">5.かけっこ！</a><br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=ibingo.htm\">6.ﾒｰﾙでﾋﾞﾝｺﾞ！</a><br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=iquiz.htm\">7.ｶﾙﾄｸｲｽﾞ！</a><br>\n";
		print "<hr>\n";
		print "<a href=\"mri.cgi?age=$age&ps=irole.htm\">ﾙｰﾙ</a><br>\n";
		print "<a href=\"mri.cgi?age=$age&ps=isyohinget.htm\">賞品の獲得の仕方</a><br>\n";
		print "<br>\n";
		print "<br>\n";
		##print "<a href=\"mri.cgi?age=$age&ps=igprank.htm\">前月のランキング</a><br>\n";
		print "<a href=\"mailto:mri\@anetm.com?subject=VCON&body=$age\">ﾛｸﾞｲﾝﾍﾟｰｼﾞ取得</a><br>\n";
		print "<br>\n";
		print "<hr>\n";
		print "主催：<a href=mri.cgi?age=$age&ps=ioffice.htm>アイネットマコト</a>\n";
		print "</body>\n";
		print "</html>\n";
	}


