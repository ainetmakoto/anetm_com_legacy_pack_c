#!/usr/local/bin/perl

###新規登録専用CGI

# 作業用ディレクトリ
$PCMOJPATH='/home/homepage/public_html/r';

##新型スーパードメイン
#テスト環境ＣＧＩルート
#$PCSSL_10 = 'http://anetm.com/test/r';	#ＳＳＬ
#$PCSSL_20 = 'http://anetm.com/test/r';	#通常


#本番環境ＣＧＩルート
$PCSSL_10 = 'http://anetm.com/r';	#ＳＳＬ
$PCSSL_20 = 'http://anetm.com/r';	#通常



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
		print "<title>七福神のﾒｰﾙでﾋﾞﾝｺﾞ：モバイル</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ieb.gif></center><br>\n";
		print "図書券2000円分が狙って当たる！（毎月3名様）<br>\n";
		print "<a href=\"mailto:rri\@anetm.com?subject=EB&body=$age\">1.応募登録(無料)</a><br>\n";
		print "<a href=\"rri.cgi?age=$age&ps=igp.htm\">2.BPって何?</a><br>\n";
		print "<br>\n";
		print "<hr>\n";
		print "・七福神のiゲーム<br>\n";
		print "<a href=\"rri.cgi?age=$age&ps=ibingo.htm\">6.メールでビンゴ！</a><br>\n";
		print "<hr>\n";
		print "<a href=\"rri.cgi?age=$age&ps=irole.htm\">ルール</a><br>\n";
		print "<a href=\"rri.cgi?age=$age&ps=isyohinget.htm\">賞品の獲得の仕方</a><br>\n";
		print "<br>\n";
		print "<br>\n";
		##print "<a href=\"rri.cgi?age=$age&ps=igprank.htm\">前月のランキング</a><br>\n";
		print "<a href=\"mailto:rri\@anetm.com?subject=EB&body=$age\">ﾋﾞﾝｺﾞｶｰﾄﾞ設定ﾍﾟｰｼﾞ取得</a><br>\n";
		print "<br>\n";
		print "<hr>\n";
		print "主催：<a href=rri.cgi?age=$age&ps=ioffice.htm>アイネットマコト</a>\n";
		print "</body>\n";
		print "</html>\n";


	}elsif ($ps eq 'ibingo.htm'){

		print "<html>\n";
		print "<head>\n";
		print "<title>七福神のﾒｰﾙでﾋﾞﾝｺﾞ</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ieb.gif></center><br>\n";
		print "七福神のﾒｰﾙでﾋﾞﾝｺﾞ！<br><br>\n";
		print "\n";
		print "チャレンジ<br>\n";
		print "ビンゴラインを揃えて  高額ＢＰを手に入れよう！<br>\n";
		print "手に入れたＢＰは蓄積されていき、月間ランキングで賞品が当たる！<br>\n";
		print "重複当選もありありの、まさにバトル！狙える懸賞の王道を目指してます！！<br><br>\n";
		print "\n";
		print "５×５の２５マスのカード<br>\n";
		print "１～２５までのユニークな数字が描かれています。<br>\n";
		print "番号の配置はお好みで決めることが出来ます。<br>\n";
		print "１～２５までのユニークな数字を１５回抽選します。<br>\n";
		print "一日で完結しますので、毎日お遊びいただけます。<br>\n";
		print "それでは、健闘を祈っています！<br>\n";
		print "<a href=\"mailto:rri\@anetm.com?subject=EB&body=$age\">ﾋﾞﾝｺﾞｶｰﾄﾞ設定ﾍﾟｰｼﾞ取得(無料)</a><br>\n";
		print "\n";
		print "<a href=\"rri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";



	}elsif ($ps eq 'igp.htm'){

		print "<html>\n";
		print "<head>\n";
		print "<title>七福神のﾒｰﾙでﾋﾞﾝｺﾞ</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ieb.gif></center><br>\n";
		print "ＢＰ<br><br>\n";
		print "<img src=\"images/bp.gif\" alt=\"ＢＰってなんじゃぁ？\" width=\"100\" border=\"0\">\n";
		print "ＢＰとは、グローバルポイントの略称で、七福神のﾒｰﾙでﾋﾞﾝｺﾞで使用する通貨の単位です。<br>\n";
		print "<br>\n";
		print "ＢＰは、七福神のﾒｰﾙでﾋﾞﾝｺﾞのサービスを利用する事で増減していきます。<br>\n";
		print "<br>\n";
		print "ＢＰを獲得して、月間ＢＰランキングで賞品が当たります。（月間で獲得したＢＰによるランキングです）<br>\n";
		print "<br>\n";
		print "<a href=\"rri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";

	}elsif ($ps eq 'ilogin.htm'){


		print "<html>\n";
		print "<head>\n";
		print "<title>七福神のﾒｰﾙでﾋﾞﾝｺﾞ</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ieb.gif></center><br>\n";
		print "ユーザールームへログインします\n";
		print "\n";
		print "<form action=../r.cgi method=POST name=Form>\n";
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
		print "<a href=\"rri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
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
		print "<a href=\"rri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";


	}elsif ($ps eq 'ireg.htm'){


		print "<html>\n";
		print "<head>\n";
		print "<title>七福神のﾒｰﾙでﾋﾞﾝｺﾞ</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ieb.gif></center><br>\n";
		print "ユーザー登録します\n";
		print "\n";
		print "<form action=../r.cgi method=POST name=Form>\n";
		print " <input type=\"hidden\" name=MEMBID value=\"ZZZZZZZZZZ\" >\n";
		print " <input type=\"hidden\" name=AC value=\"\" >\n";
		print " <input type=\"hidden\" name=SC value=\"ISD_NEWMEMBTRKOK\" >\n";
		print " <input type=\"hidden\" name=\"z\" value=\"no\" >\n";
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
		print "<a href=\"rri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";

	}elsif ($ps eq 'irole.htm'){


		print "<html>\n";
		print "<head>\n";
		print "<title>七福神のﾒｰﾙでﾋﾞﾝｺﾞ</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ieb.gif></center><br>\n";
		print "ルール\n";
		print "<br><br>\n";
		print "七福神のﾒｰﾙでﾋﾞﾝｺﾞのサービスをご利用頂いて、たくさんのＢＰを獲得してください。<br>\n";
		print "結果的に、その獲得した月間ＢＰランキングによって、当選者が決まります。<br>\n";
		print "また、不正な行為を行った場合は、その当選の権利等失われますので、ご注意ください。<br>\n";
		print "<br>\n";
		print "快適に、より安全にお楽しみいただくため、お守りください。  <br>\n";
		print "<a href=\"rri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";

	}elsif ($ps eq 'isyohinget.htm'){

		print "<html>\n";
		print "<head>\n";
		print "<title>七福神のﾒｰﾙでﾋﾞﾝｺﾞ</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ieb.gif></center><br>\n";
		print "賞品の獲得の仕方<br><br>\n";
		print "毎月、七福神のﾒｰﾙでﾋﾞﾝｺﾞで獲得した月間のＢＰランキングが発表されます。<br>\n";
		print "<br>\n";
		print "その中で、１位、２位、３３位の方３名様へ<br>\n";
		print "図書券2000円分を賞品としてプレゼントいたします。<br>\n";
		print "ただし、順位重複の場合は抽選となります。<br>\n";
		print "<br>\n";
		print "<br>\n";
		print "<a href=\"rri.cgi?age=$age&ps=irole.htm\">ゲームでのＢＰの獲得の仕方は、<br>\n";
		print "こちらを参照してください。</a><br>\n";
		print "<br>\n";
		print "<a href=\"igprank.htm\">賞品の当選者へは、当ホームページ上で発表し、<br>\n";
		print "当選されましたお客様へもメールにてご連絡差し上げます。</a> <br>\n";
		print "<br>\n";
		print "<a href=\"rri.cgi?age=$age&ps=index.htm\">戻る</a><br>\n";
		print "<br>\n";
		print "</body>\n";
		print "</html>\n";

	}else{

		print "<html>\n";
		print "<head>\n";
		print "<title>七福神のﾒｰﾙでﾋﾞﾝｺﾞ：モバイル</title>\n";
		print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		print "</head>\n";
		print "<body bgcolor=\"#FFFFFF\">\n";
		print "<center><img src=images/ieb.gif></center><br>\n";
		print "図書券2000円分が狙って当たる！（毎月3名様）<br>\n";
		print "<a href=\"mailto:rri\@anetm.com?subject=EB&body=$age\">1.応募登録(無料)</a><br>\n";
		print "<a href=\"rri.cgi?age=$age&ps=igp.htm\">2.BPって何?</a><br>\n";
		print "<br>\n";
		print "<hr>\n";
		print "・七福神のiゲーム<br>\n";
		print "<a href=\"rri.cgi?age=$age&ps=ibingo.htm\">6.メールでビンゴ！</a><br>\n";
		print "<hr>\n";
		print "<a href=\"rri.cgi?age=$age&ps=irole.htm\">ルール</a><br>\n";
		print "<a href=\"rri.cgi?age=$age&ps=isyohinget.htm\">賞品の獲得の仕方</a><br>\n";
		print "<br>\n";
		print "<br>\n";
		##print "<a href=\"rri.cgi?age=$age&ps=igprank.htm\">前月のランキング</a><br>\n";
		print "<a href=\"mailto:rri\@anetm.com?subject=EB&body=$age\">ﾋﾞﾝｺﾞｶｰﾄﾞ設定ﾍﾟｰｼﾞ取得</a><br>\n";
		print "<br>\n";
		print "<hr>\n";
		print "主催：<a href=rri.cgi?age=$age&ps=ioffice.htm>アイネットマコト</a>\n";
		print "</body>\n";
		print "</html>\n";

	}



sub sub_p16strlength {

	# サブルーチンで引数を受け取る
	my ($arg1) = @_;

	$arg1 = $arg1.'';

	return length($arg1);

}
1;
