#!/usr/local/bin/perl
##########################################
#  ツクル君の独り言ルーム表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_HITORIGOTOROOM {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_ANMMEMB();

	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "\n";
	print "<head>\n";
	print "<title>ツクル君の独り言ルーム</title>\n";
	print "<meta content=text/html; charset=shift_jis http-equiv=Content-Type>\n";
	print "<meta content='Microsoft FrontPage 4.0' FrontPage 3.0 name=GENERATOR>\n";

	print "		<style media=\"screen\" type=\"text/css\">\n";
	print "  <!--\n";
	print "body { color: black; font-size: 12px ;}\n";
	print "td { color: black; font-size: 12px ;}\n";
	print "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	print "a:hover { color: #FF0000; font-size: 12px; text-decoration: underline ;}\n";
	print "  -->\n";
	print "</style>\n";

	print "</head>\n";
	print "\n";
	print "<body bgcolor=\"#CCCCFF\">\n";
	print "\n";
	print "\n";
	print "	<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;


	print "<center><img border=0 src=$PCIMAGFILE/tukurumgztittle.gif><br><img border=0 src=$PCIMAGFILE/tukurumgztittle2.gif><br></center> \n";
        print "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";
	print "</center> \n";

	print "<br>\n";
	print "\n";

	print "<center>\n";
	print "<a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_WEBSELKEN&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\"><font size=3>ツクル君のカルトクイズを 検索する</font></a>\n";
	print "</center>\n";

	print "<center>\n";
	print "<table><tr><td>\n";

	print "<br>\n";
	print "<br>\n";
	print "以下は、ツクル君の独り言メールマガジンのサンプルです。<br>\n";
	print "マガジンは、週刊です。（毎週火曜配信）<br>\n";
	print "<br>\n";
	print "購読する・しないは、ユーザー様の意志にお任せしています。<br>\n";
	print "購読する場合は、購読にチェックをいれます。<br>\n";
	print "購読をしない、または解除する場合は、購読のチェックをはずします。<br>\n";
	print "<br>\n";
	print "ただいま、準備中です。いましばらくおまちください・・・<br>\n";
	print "<br>\n";
	print "【以下は、サンプルです】<br>\n";
	print "ツクル君の独り言メールマガジン===================Vol .1<br>\n";
	print "<br>\n";
	print "創刊おめでとうキャンペーン！<br>\n";
	print "<br>\n";
	print "□目次<br>\n";
	print "<br>\n";
	print "１．ツクル君の独り言<br>\n";
	print "２．ツクル君の裏話<br>\n";
	print "３．ツクル君のカルトクイズ<br>\n";
	print "４．ツクル君のしゃべる川柳<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "□■□■□■□■□■□■□■□■□■□■□■□■□■□■<br>\n";
	print "<br>\n";
	print "１．ツクル君の独り言<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "    あなたのツクル君に、言わせたいメッセージ登録が可能\です！<br>\n";
	print "<br>\n";
	print "    バンバン言わせて、ストレス発散してねっ！<br>\n";
	print "<br>\n";
	print "    → http://anetm.com/********<br>\n";
	print "<br>\n";
	print "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━<br>\n";
	print "【ケース１】<br>\n";
	print "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・<br>\n";
	print "    ツクル君の独り言（Ｂさんからの投稿）<br>\n";
	print "<br>\n";
	print "    ツクル君「この間、友達４人で怖い話していたときなんだけど」<br>\n";
	print "<br>\n";
	print "    ツクル君「怖い話をしていた友達の部屋は、アパート３階の部屋」<br>\n";
	print "<br>\n";
	print "    ツクル君「んで、なんか盛り上がっていたときでね」<br>\n";
	print "<br>\n";
	print "    ツクル君「途中で、トイレにいきたくなってっ」<br>\n";
	print "<br>\n";
	print "    ツクル君「１人でいくのはちょっと、きがひけていたんだけど」<br>\n";
	print "<br>\n";
	print "    ツクル君「もうがまんできなくて、勇気を出してたちあがったら・・・」<br>\n";
	print "<br>\n";
	print "    七福神「・・・？」<br>\n";
	print "<br>\n";
	print "    ツクル君「窓ガラスに映った自分に、おもわず目が言って」<br>\n";
	print "<br>\n";
	print "    七福神「・・・？」<br>\n";
	print "<br>\n";
	print "    ツクル君「自分の後ろに、いるはずのない見たことない人が映っていたのっ」<br>\n";
	print "<br>\n";
	print "    七福神「うっ！ちょっとそれは、・・・」<br>\n";
	print "<br>\n";
	print "    ツクル君「んで、おもわず、キャーってさけんだらっ」<br>\n";
	print "<br>\n";
	print "    ツクル君「ドサっと音がして」<br>\n";
	print "<br>\n";
	print "    ツクル君「みんなで、音がしたほうに駆け寄ったらっ」<br>\n";
	print "<br>\n";
	print "    ツクル君「パンツをわしづかみにしていた、ちかんやろーだった」<br>\n";
	print "<br>\n";
	print "    七福神「窓の外にいたのが、映ったようにみえたんじゃなっ」<br>\n";
	print "<br>\n";
	print "    七福神「アーメン」<br>\n";
	print "<br>\n";
	print "    ツクル君「でも、顔や服装は、ちがっていたらしい・・・」<br>\n";
	print "<br>\n";
	print "    七福神「じゃぁ・・・」<br>\n";
	print "<br>\n";

	print "<br>\n";
	print "□■□■□■□■□■□■□■□■□■□■□■□■□■□■<br>\n";
	print "<br>\n";
	print "２．ツクル君の裏話<br>\n";
	print "　　<br>\n";
	print "    ねえねえしってる？<br>\n";
	print "    ツクル君の育てゲームってっ<br>\n";
	print "    開発スパン（完成にかかったに日数）<br>\n";
	print "    １週間だったんだってっ<br>\n";
	print "<br>\n";
	print "    あんれまー<br>\n";
	print "<br>\n";
	print "    最初は、今より大き目のイメージ(画像）だったんだけど、<br>\n";
	print "    i-mode 対応を意識して、今のサイズになったんだっ<br>\n";
	print "<br>\n";
	print "    でかいサイズって・・・<br>\n";
	print "<br>\n";
	print "　　　　　次回につづく<br>\n";
	print "<br>\n";
	print "□■□■□■□■□■□■□■□■□■□■□■□■□■□■<br>\n";
	print "<br>\n";
	print "３．ツクル君のカルトクイズ<br>\n";
	print "<br>\n";
	print "　　今回登録した問題<br>\n";
	print "<br>\n";
	print "　　　　なぞなぞ<br>\n";
	print "　　　　将棋はじめのいっぽ<br>\n";
	print "<br>\n";
	print "        の２つです。ありがとう！<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "	さあっあなたは何点とれる？<br>\n";
	print "<br>\n";
	print "　　　　なぞなぞ問題をやる<br>\n";
	print "        http://anetm.com/*****<br>\n";
	print "<br>\n";
	print "　　　　将棋はじめのいっぽ問題をやる<br>\n";
	print "        http://anetm.com/*****<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "	　　　　　　　あなたの出題クイズ大募集！<br>\n";
	print "<br>\n";
	print "□■□■□■□■□■□■□■□■□■□■□■□■□■□■<br>\n";
	print "　　　　<br>\n";
	print "４．ツクル君のしゃべる川柳<br>\n";
	print "<br>\n";
	print "    気がつけば、ＧＰばらまき、ツクル君<br>\n";
	print "<br>\n";
	print "    終電で、酒癖悪い、おやじたち<br>\n";
	print "<br>\n";
	print "    大雨で、あせり走って、溝に落ち<br>\n";
	print "<br>\n";
	print "　　<br>\n";
	print "　　　　　　　　あなたの川柳大募集！<br>\n";
	print "<br>\n";
	print "	　　　　　　　　上記のように、５、７、５　形式でお願いします。<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "【サンプルここまでです】<br>\n";
	print "<br>\n";

	print "</td></tr></table>\n";
	print "</center>\n";


	print "<center>\n";
	print "<br>\n";
	print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-2)>\n";
	print "</center>\n";
	print "	</FORM>\n";
	print "<br>\n";
	print "Copyright(c)2001 Ai Net Makoto. All rights reserved.\n";
	print "<br>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

