#!/usr/local/bin/perl
##########################################
#  ギャンブル大帝ルーム表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_GYANMONST {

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
	print "<title>ギャンブル大帝ルーム：ＣＲモンスターはうすシュミレータダウンロード</title>\n";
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
	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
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


	print "<center><img border=0 src=$PCIMAGFILE/gambletittle.gif><br><img border=0 src=$PCIMAGFILE/gambletittle2.gif><br></center> \n";
        print "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";
	print "</center> \n";

	print "<br>\n";
	print "\n";

#	print "<center>\n";
#	print "<a href=\"$PCCGINAME_00?SC=DSP_WEBSELKEN&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\"><font size=3>ツクル君のカルトクイズを 検索する</font></a>\n";
#	print "</center>\n";

	print "<center>\n";
	print "<table><tr><td>\n";

	print "<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "今後もどしどしリリースしていきマース！！<br>\n";
	print "<br>\n";
	print "私は、こうして、月間３０万を手に入れた！（実話）<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "デジパチ（パチンコ）の大当たりする仕組みの概略です。<br>\n";
	print "現在では、そのほとんどの機種が、以下の方式を採用しています。<br>\n";
	print "<br>\n";
	print "では、どうやって大当たりするのか？<br>\n";
	print "パチンコ台（ＣＲ期）には、<br>\n";
	print "ループカウンタとよばれる、ルーレットみたいなものが、回転しています。<br>\n";
	print "<br>\n";
	print "そして、このルーレットの中には、あたりの数字があり、それを引くことによって、<br>\n";
	print "大当たりし、フィーバーします。<br>\n";
	print "<br>\n";
	print "機種によってさまざまですが、このルーレットの値は、大体 0～315 までの連番からなっています。<br>\n";
	print "そして、その連番の中で、１つだけあたりの数字、（ここでは、7 としましょう）があり、<br>\n";
	print "それを、いかに引けるかという、引きの強さが必要となります。<br>\n";
	print "<br>\n";
	print "上記の場合、0の数字から連番で、1,2,3・・・315 ということで、 316個の数字がならんだ<br>\n";
	print "ルーレットですが、このうち、7という数字１つだけが大当たりと仮定した場合、<br>\n";
	print "確率は、316分の1 で大当たりすることとなるわけです。<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "いいかえると、常に 316 枚の数字の書いてあるカードから、あなたが、１枚だけ<br>\n";
	print "そのカードを引き、そのカードの番号が何であるかで、あたりかはずれかが決定されるわけです。<br>\n";
	print "<br>\n";
	print "316分の1 の確率って、難しいように思えますが、やり方次第では、この当選期待値（確率じゃない）<br>\n";
	print "を引き上げることは可能\です。<br>\n";
	print "<br>\n";
	print "さいころを例にあげると、もっとわかりやすいかと思います。<br>\n";
	print "<br>\n";
	print "さいころの目は、全部で６つあり、それぞれがの面に、１～６までの数字が刻まれています。<br>\n";
	print "そこで、数字の１が出る確率は、さいころを何度振っても 6分の1 です。<br>\n";
	print "<br>\n";
	print "しかし、数字の１が出る期待値は、さいころを振るたびに変動します。<br>\n";
	print "<br>\n";
	print "さいころを何度振っても、数字の１がでなかったときに、次回さいころを振った場合の<br>\n";
	print "数字の１がでる期待がもてることは、おのずとわかってくるかと思います。<br>\n";
	print "（ただし、確率は、常に 6分の1 であることには、かわりありません）<br>\n";
	print "<br>\n";
	print "これは、確率の収束が働いているものであり、確率が低いほど、その効果が期待できます。<br>\n";
	print "<br>\n";
	print "では、316分の1 ではどうか・・・<br>\n";
	print "<br>\n";
	print "某パチンコ雑誌では、367分の1 のＣＲデジパチ（ＣＲモンスターｘｘｘ）は、８時間打ち続けることで、<br>\n";
	print "確率の収束が期待できる。（負けにくくなる）<br>\n";
	print "とありました。<br>\n";
	print "<br>\n";
	print "ということは、316分の1 のほうがもっと短時間で、確率の収束が期待できるのではないでしょうか・・・<br>\n";
	print "<br>\n";
	print "以下のアプリケーションは、ループカウンタを実際に再現し、どういう回転数でどれくらい大当たりの<br>\n";
	print "期待が持てるのかをシュミレートするものです。（フリーソ\フトです。ですが、著作権は、アイネットマコトにあります。）<br>\n";
	print "<br>\n";
	print "あと、確率が変動する（確変）図柄で当たると、次回の大当たりの確率が、約 5分の1（ここでいえば、50分の１） まで引き下がり、<br>\n";
	print "なおも、もちだまも減らないようになる仕掛けが施されています。<br>\n";
	print "<br>\n";
	print "これは、確率の収束の決め手にもなる部分です。<br>\n";
	print "つまり、勝てるようにもっていくのは、運任せだけでなく、<br>\n";
	print "みずからの戦法によっても導き出すことが可能\ということです。<br>\n";
	print "<br>\n";
	print "その戦法とは？<br>\n";
	print "違法行為とされる、変則うち（単発うちなど）をしなくても、勝ちにもっていくことも可能\です。<br>\n";
	print "（ようは、負けにくくするところがポイントとなります）<br>\n";
	print "<br>\n";
	print "■戦術１<br>\n";
	print "等価交換は別ですが、それ以外の交換制の場合は、現金投資をいかに少なくして、持ち玉で勝負するかがポイントです。<br>\n";
	print "<br>\n";
	print "■戦術２<br>\n";
	print "１８：００以降の現金投資は、しない。<br>\n";
	print "これは、閉店までの時間を考慮した場合、確率の収束の見込みがなく、負けやすい状況を自らが作り出しているといえます。<br>\n";
	print "<br>\n";
	print "■戦術３<br>\n";
	print "確変で連荘すればするほど、確変終了後の次回大当たり期待値が高まっている。<br>\n";
	print "これは、確変中は、他のルーレットの大当たり値（最初は、7だけがあたりの数字だったが、 77や、100 といった数字での当選もある）<br>\n";
	print "が、増えていることによって確変を再現している機種が多いので、確変終了後のルーレット大当たり値である 7 を引くまでの回転中に、<br>\n";
	print "他の数字で、当選して大当たりし、7 を引く時間稼ぎをしていると考えられるためである。<br>\n";
	print "（ただし、それを踏まえて、確率が 316分の1 といった具合や、くぎの調整がなされているため、状況にもよるが、期待は持てる）<br>\n";
	print "ということは、確変終了後に、すぐやめるのは、極力しないほうがよい。<br>\n";
	print "<br>\n";
	print "■戦術４<br>\n";
	print "２１：００以降の勝負は、持ちだまであっても、あきらめる。<br>\n";
	print "これは、確変を万が一引いた場合、それを消化する時間が限られてくるため、自らを厳しい状況に追い込む結果となると思われるためです。<br>\n";
	print "人間引き際が肝心です。<br>\n";
	print "<br>\n";
	print "■戦術５<br>\n";
	print "現金投資の上限を決める。<br>\n";
	print "人それぞれですが、現金投資のボーダーラインを持っておくことは重要です。<br>\n";
	print "ちなみに、５万をボーダーとし、引けそうな感じがし場合は、７万までやる（ただし、勝ちではなく、負けを少なくする目的）<br>\n";
	print "などです。<br>\n";
	print "大半は、４万をこえる投資をした場合は、そのほとんどが回収に、おわれるようです。<br>\n";
	print "（勝ちに持っていくのは厳しい）<br>\n";
	print "<br>\n";
	print "■戦術６<br>\n";
	print "今日は、ついてないなと感じたら、ダラダラせずに、思い切ってやめる。<br>\n";
	print "たとえ、代わりの人が、あなたがやめた直後でに、大当たりを引いたとしても、それは、あくまで偶然であり、<br>\n";
	print "あなたがそのまま、打ちつづけたとしても、同じように当たったかというと、そういえないものもあると考えられます。<br>\n";
	print "引き際は、大切にすることが必要です。<br>\n";
	print "<br>\n";
	print "■戦術７<br>\n";
	print "くぎのよい台をねらう。<br>\n";
	print "とにかく、回る台（スタートチャッカーによく入り、保留が３を超える状態を保てる台）で勝負する。<br>\n";
	print "<br>\n";
	print "■戦術８<br>\n";
	print "前日出ている（大当たりの回数が多い）から今日は、出ないだろうなどと決めては、いけない。<br>\n";
	print "とにかく、そういう台でも、くぎがよければ、おおはまりに入っても取り返しやすい。<br>\n";
	print "また、客もさけるようなので、くぎは案外よかったりする・・・<br>\n";
	print "<br>\n";
	print "■戦術９<br>\n";
	print "台のはしごをしない。<br>\n";
	print "台を次から次に変わるのは、やめる。<br>\n";
	print "１台を粘り強くうつことによって、その台の収束をねらう！<br>\n";
	print "<br>\n";
	print "■戦術１０<br>\n";
	print "熱くならない！。<br>\n";
	print "ギャンブルで、熱くなると不思議と、引きを弱めたりするものです・・・<br>\n";
	print "とにかく、冷静沈着に、勝負に挑む！<br>\n";
	print "熱くあればなるほど、判断を誤りやすと思います・・・<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "以上、１０の戦術で、367.5分１のＣＲモンスターｘｘｘに、実践で挑み、<br>\n";
	print "月間３０万にいたった月もあり、逆に、負ける額が少なく、結果的に大勝にいあたったものです。（半年で、およそ１００万ゲット！）<br>\n";
	print "<br>\n";
	print "これらが、すべて正しいとは、断言しませんが、負けにくい何らかの結果を残してきたと、思われます。<br>\n";
	print "<br>\n";
	print "<br>\n";
	print "では、実際に、シュミレーターで、再現して分析してみてください。（確率は、367分の1 です）<br>\n";
	print "あなたのシュミレーション結果はどうでしょうか・・・<br>\n";
	print "<br>\n";
	print "開発言語：ＶＢ６<br>\n";
	print "動作環境：Win95,98,NT4 で確認。<br>\n";
	print "分析資料として、Excelを使用しています。<br>\n";
	print "分析する場合は、Excelのソ\フト（Microsoft Office)別途必要ですので、ご注意ください。<br>\n";
	print "<br>\n";
	print "<br>\n";

	print "<a href=\"http://anetm.com/dl/MONSET01/MCSETUP.EXE\"  target=\"_blank\"><font size=3>シュミレータをダウンロードするには、ここをクリック。（２Ｍバイト）</font></a><br>\n";
	print "ダウンロード後、MCSETUP.EXE を起動して、まず解凍します。（解凍先に、適当なフォルダを作成されてください）<br>\n";
	print "その後、setup.exe を起動して、セットアップを実行してください。<br>\n";
	print "また、セットアップしたシュミレータを削除する場合は、コントロールパネルのアプリケーションの追加と削除から行います。<br>\n";
	print "<br>\n";

	print "</td></tr></table>\n";
	print "</center>\n";


	print "<center>\n";
	print "<br>\n";
	print "                        このページは、このまま閉じてください。\n";
	#print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
	print "</center>\n";
	print "	</FORM>\n";
	print "<br>\n";
	print "Copyright(c)2001 Ai Net Makoto. All rights reserved.\n";
	print "<br>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

