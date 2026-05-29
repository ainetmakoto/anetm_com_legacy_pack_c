#!/usr/local/bin/perl
##########################################
#  デベロッパーツール対象検索と設定表示  2000.01.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_DTMEMBKENSAKOK {

	if ($in{'AC'} eq 'end') {
	#終了ボタン
		require "$PCMOJPATH/DSP/DSP_ANMMAINMENU.CGI";
		DSP_ANMMAINMENU();

	}


	if ($in{'AC'} eq 'DMSUBJECT') {
	#検索ルームから

		#件名の入力は必須です。

		$PistrTRIMSTR = $Dmsubject;
		COV_TRIMSTR();
		$Dmsubject=$PistrTRIMSTR;

		if (length($Dmsubject) eq 0 ) {
			$InputErrMsg1 = "デベロッパーツールの件名を入力してください。";
			DSP_INPUTERRMSG();
		}


	}



##KENSAK

	 $| = 1;


	$rr=16;

	#乱数
	$RndmsgID = int(rand $rr);
	if ($RndmsgID eq 0 ){
	#わらう
		$YImagefile='warau';
	}elsif ($RndmsgID eq 1 ){
	#ごきげんななめ
		$YImagefile='karuibyoki';
	}elsif ($RndmsgID eq 2 ){
	#超ごきげんななめ
		$YImagefile='omoibyoki';
	}elsif ($RndmsgID eq 3 ){
	#ショック
		$YImagefile='syock';
	}elsif ($RndmsgID eq 4 ){
	#永眠
		$YImagefile='eimin';

	}elsif ($RndmsgID eq 5 ){
	#えさ
		$YImagefile='syokujimati';
	}else{
	#しらふ
		$YImagefile='';
	}


	$r=0;
	$rflg=0;
	if ($Maxseq eq 0 or length($Maxseq) eq 0){
		#無制限
		$rflg=1;


	}else{

	}



	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>デベロッパーツール対象検索と設定</TITLE>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doIt(stcall,act)\n";
	print "{\n";
	print "	document.Form.AC.value = act;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";

	print "		<style media=\"screen\" type=\"text/css\">\n";
	print "  <!--\n";
	print "body { color: black; font-size: 12px ;}\n";
	print "td { color: black; font-size: 12px ;}\n";
	print "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	print "a:hover { color: #FF0000; font-size: 12px; text-decoration: underline ;}\n";
	print "  -->\n";
	print "</style>\n";

	print "</HEAD>\n";
	print "<body bgcolor=\"#CCCCFF\">\n";

	print "	<img src=$PCIMAGFILE/tittlesmal.gif  border=0>\n";
	print "<center><img border=0 src=$PCIMAGFILE/devtoolstittle.gif><img border=0 src=$PCIMAGFILE/devtoolstittle2.gif><br></center>\n";

	print "<FORM ACTION=\"$PCCGINAME_00\" METHOD=\"POST\" NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=AC >\n";
	print "<INPUT TYPE=hidden NAME=SC VALUE=\"DSP_DTMEMBKENSAKOK\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";


	#print "<input type=\"hidden\" name=\"RANKID\"  value=\"$RankID\" >\n";



	$Kensak1 ='';
	$Kensak2 ='';


	$PistrSINGQSTR = $Ybnno;
	COV_SINGQSTR();
	$Ybnno=$PistrSINGQSTR;

	$PistrSINGQSTR = $Dmsubject;
	COV_SINGQSTR();
	$Dmsubject=$PistrSINGQSTR;


	#検索ＳＱＬを作成します。
	#ここに、検索ロジックを埋め込みます。
	#現在は、固定ＳＱＬを発行
	$Kensak ='';
	if (length($Dmsubject) eq 0  ) {
	}else{
		if (length($Kensak) eq 0 ) {
			$Kensak = "(";
			$Kensak .= "  ".$PCTABLE_6180.".DMSUBJECT Like '".$Dmsubject."%'";
			$Kensak .= " OR ".$PCTABLE_6180.".DMSUBJECT Like '%".$Dmsubject."%'";
			$Kensak .= " OR ".$PCTABLE_6180.".DMSUBJECT Like '%".$Dmsubject."'";
			$Kensak .= " OR ".$PCTABLE_6180.".DMSUBJECT = '".$Dmsubject."'";
			$Kensak .= ")";
		}else{
			$Kensak .= " AND ";
			$Kensak .= "(";
			$Kensak .= "  ".$PCTABLE_6180.".DMSUBJECT Like '".$Dmsubject."%'";
			$Kensak .= " OR ".$PCTABLE_6180.".DMSUBJECT Like '%".$Dmsubject."%'";
			$Kensak .= " OR ".$PCTABLE_6180.".DMSUBJECT Like '%".$Dmsubject."'";
			$Kensak .= " OR ".$PCTABLE_6180.".DMSUBJECT = '".$Dmsubject."'";
			$Kensak .= ")";
		}
	}
	print "	<INPUT TYPE=hidden NAME=DMSUBJECT value=\"$Dmsubject\" >\n";


	print "	<INPUT TYPE=hidden NAME=YBNNO value=\"$Ybnno\" >\n";
	print "	<INPUT TYPE=hidden NAME=SYEARID value=\"$SYearID\" >\n";
	print "	<INPUT TYPE=hidden NAME=EYEARID value=\"$EYearID\" >\n";


	if (length($Kensak) eq 0 ) {
	}else{
		$Kensak2 .= "  (  ".$Kensak." ) ";
	}



##ここからは、複数条件で生成するぞ！
####検索条件の生成
#
#	#ここに、検索ロジックを埋め込みます。
#	#現在は、固定ＳＱＬを発行
#
#	###############ここでは、性別の検索条件を指定します
#	$r=0;
#	while(1) {
#		$r++;
#		if ($r > $Maxseq3  ){
#			last;
#		}
#		@Fields = ('UKSEX'.$r);
#		foreach (@Fields) {
#		$Ukchk = $in{$_};
#		}
#
#		@Fields = ('ULSEX'.$r);
#		foreach (@Fields) {
#		$VSexID = $in{$_};
#		}
#
#		if($Ukchk eq 'on'){
#		#チェックをつける
#			
#
#			if (length($Kensak1) eq 0 ) {
#				$Kensak1 = $PCTABLE_6010.".SEXID = '".$VSexID."'";
#			}
#			else {
#				$Kensak1 = $Kensak1." OR ".$PCTABLE_6010.".SEXID = '".$VSexID."'";
#			}
#
#
#		}
#
#		$Ukchk2 = 'UKSEX'.$r;
#		print "<input type=hidden name=$Ukchk2 value=\"$Ukchk\">\n";
#		$Uklst = 'ULSEX'.$r;
#		print "<INPUT TYPE=hidden NAME=$Uklst value=\"$VSexID\">\n";
#
#	}
#	print "                        <INPUT TYPE=\"hidden\" NAME=\"MAXSEQ3\" value=\"$r\" >\n";
#
#
#
#	if (length($Kensak) eq 0 ) {
#		if (length($Kensak1) eq 0 ) {
#		}else{
#			if (length($Kensak2) eq 0 ) {
#				$Kensak2 .= "  (  ".$Kensak1." ) ";
#				$Kensak2 .= " AND ".$PCTABLE_6183.".KSEXID = '".$PCDMFLG_01."'";
#			}else{
#				$Kensak2 .= " AND (  ".$Kensak1." ) ";
#				$Kensak2 .= " AND ".$PCTABLE_6183.".KSEXID = '".$PCDMFLG_01."'";
#			}
#		}
#
#	}else{
#		if (length($Kensak1) eq 0 ) {
#		}else{
#			if (length($Kensak2) eq 0 ) {
#				$Kensak2 .= " AND (  ".$Kensak1." ) ";
#				$Kensak2 .= " AND ".$PCTABLE_6183.".KSEXID = '".$PCDMFLG_01."'";
#			}else{
#				$Kensak2 .= " AND (  ".$Kensak1." ) ";
#				$Kensak2 .= " AND ".$PCTABLE_6183.".KSEXID = '".$PCDMFLG_01."'";
#			}
#		}
#	}
#	$Kensak1 ='';









	###############ここでは、ジャンルの検索条件を指定します
	$r=0;
	while(1) {
		$r++;
		if ($r > $Maxseq13  ){
			last;
		}
		@Fields = ('UKDTJANRU'.$r);
		foreach (@Fields) {
		$Ukchk = $in{$_};
		}

		@Fields = ('ULDTJANRU'.$r);
		foreach (@Fields) {
		$VDtjanruID = $in{$_};
		}

		if($Ukchk eq 'on'){
		#チェックをつける
			

			if (length($Kensak1) eq 0 ) {
				$Kensak1 = $PCTABLE_6180.".DTJANRUID = '".$VDtjanruID."'";
			}
			else {
				$Kensak1 = $Kensak1." OR ".$PCTABLE_6180.".DTJANRUID = '".$VDtjanruID."'";
			}


		}

		$Ukchk2 = 'UKDTJANRU'.$r;
		print "<input type=hidden name=$Ukchk2 value=\"$Ukchk\">\n";
		$Uklst = 'ULDTJANRU'.$r;
		print "<INPUT TYPE=hidden NAME=$Uklst value=\"$VDtjanruID\">\n";

	}
	print "                        <INPUT TYPE=\"hidden\" NAME=\"MAXSEQ13\" value=\"$r\" >\n";


	if (length($Kensak) eq 0 ) {
		if (length($Kensak1) eq 0 ) {
		}else{
			if (length($Kensak2) eq 0 ) {
				$Kensak2 .= "  (  ".$Kensak1." ) ";
			}else{
				$Kensak2 .= " AND (  ".$Kensak1." ) ";
			}
		}

	}else{
		if (length($Kensak1) eq 0 ) {
		}else{
			if (length($Kensak2) eq 0 ) {
				$Kensak2 .= " AND (  ".$Kensak1." ) ";
			}else{
				$Kensak2 .= " AND (  ".$Kensak1." ) ";
			}
		}
	}



	$Kensak1 ='';



	$Kensak=$Kensak2;






#	#最後のODERID以上をみます。
#	if (length($Sjyoken1) eq 0 or length($Sjyoken2) eq 0  ) {
#	}else{
#		if (length($Kensak) eq 0 ) {
#			$Kensak = "  (CONCAT(".$PCTABLE_6610.".KENMEMBID ";
#			$Kensak .= " , ".$PCTABLE_6610.".TRKYMD )";
#			$Kensak .= " > '".$Sjyoken1.$Sjyoken2."' )";
#		}else{
#			$Kensak .= " AND (CONCAT(".$PCTABLE_6610.".KENMEMBID ";
#			$Kensak .= " , ".$PCTABLE_6610.".TRKYMD )";
#			$Kensak .= " > '".$Sjyoken1.$Sjyoken2."' )";
#		}
#	}

	if (length($Sjyoken1) eq 0 and length($Sjyoken2) eq 0  ) {
	}else{
		if (length($Kensak) eq 0 ) {
			$Kensak .= "  ".$PCTABLE_6180.".ODERID ";
			$Kensak .= " < '".$Sjyoken1."' ";
		}else{
			$Kensak .= " AND ".$PCTABLE_6180.".ODERID ";
			$Kensak .= " < '".$Sjyoken1."' ";
		}
	}

##掲載中のステータスのみ表示します。

	if (length($Kensak) eq 0 ) {
		$Kensak .= "  ".$PCTABLE_6180.".ODERSTS ";
		$Kensak .= " = '".$PCODERSTS_60."' ";
	}else{
		$Kensak .= " AND ".$PCTABLE_6180.".ODERSTS ";
		$Kensak .= " = '".$PCODERSTS_60."' ";
	}



	$r=0;


#	if ($Ukadatchk eq 'on'){
#
#		$PistrKENSAK = $Kensak;
#		SQL_CHK_6010_ALLKENSAK4();
#		$sthm = $sth;
#	}else{
#
#		$PistrKENSAK = $Kensak;
#		SQL_CHK_6010_ALLKENSAK3();
#		$sthm = $sth;
#	}
#


##検索結果のメンバーIDで、さらにデベロッパーツール登録しているメンバーで、リンクをはります。
##また、検索条件の限定ともリンクをはり、公開するを選定しているものだけを検索します。

	#最初の検索か？
	if ($Maxseq24 eq 1){

		$PistrKENSAK = $Kensak;
		SQL_CHK_6180_ALLKENSAK();
		$sthu = $sth;

		$Maxseq22=$intRet;

		#Limitで検索を実行します。
		#何件目から何件を指定します。
		$Kenst=($Maxseq24-1)*$Maxseq;
		$PistrLIMIT="  $Maxseq ";
		$PistrKENSAK = $Kensak;
		SQL_CHK_6180_ALLKENSAK();
		$sthu = $sth;

	}else{
		#Limitで検索を続行します。

		#Limitで検索を実行します。
		#何件目から何件を指定します。
		$Kenst=($Maxseq24-1)*$Maxseq;
		$PistrLIMIT="  $Maxseq ";
		$PistrKENSAK = $Kensak;
		SQL_CHK_6180_ALLKENSAK();
		$sthu = $sth;

	}


	$OderID='';

	$Sqlget=$ls_sql1;
	$Recget=$intRet;



	print "<table WIDTH=100% border=0 >\n";
	print "<tr><td>\n";
	$rr=8;

	#乱数
	$RndmsgID = int(rand $rr);
	if ($RndmsgID eq 0 ){
	#わらう
		print "<center><img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><font size=2 color=#0000FF>「デベロッパーツールゲット！！」</font></center><br>\n";
	}elsif ($RndmsgID eq 1 ){
	#ごきげんななめ
		print "<center><img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><font size=2 color=#0000FF>「ＶＣＯＮだからできる！！・・・無料！！・・・！」</font></center><br>\n";
	}elsif ($RndmsgID eq 2 ){
	#超ごきげんななめ
		print "<center><img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><font size=2 color=#0000FF>「ジャンルも幅広い！・・・・あなたの趣向に合ったツールゲット！！・・・ＶＣＯＮだから！」</font></center><br>\n";
	}elsif ($RndmsgID eq 3 ){
	#ショック
		print "<center><img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><font size=2 color=#0000FF>「デベロッパーツールゲット！！・・・ＶＣＯＮだからできる！！・・・無料！！・・・」</font></center><br>\n";
	}elsif ($RndmsgID eq 4 ){
	#永眠
		print "<center><img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><font size=2 color=#0000FF>「デベロッパーツールで、開発コスト削減・・・ＶＣＯＮだからできる！！・・・無料！！」</font></center><br>\n";

	}elsif ($RndmsgID eq 5 ){
	#えさ
		print "<center><img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><font size=2 color=#0000FF>「ＶＣＯＮだからできる！！・・・無料！！・・・ツールツール・・・・ツールゲット！！」</font></center><br>\n";
	}else{
	#しらふ
		#print "<center><img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><font size=2 color=#0000FF>「デベロッパーツールで、一発ゲット！！」</font></center><br>\n";


		print "<center><MARQUEE WIDTH=100% BEHAVIOR=alternate >\n";
		print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ></MARQUEE><br>\n";

	}

	print "<center><font size=4 color=#0000FF>件数：$Maxseq22</font> です。  \n";
	print "<font size=4 color=#0000FF>$Maxseq24 ページ目を表\示しています。</font><br></center>\n";
	print "</td></tr>\n";
	print "</table ></center>\n";

	if ($intRet eq 0){
	#ユーザー該当なし


		print "            <p>あなたが検索したデベロッパーツールは、残念ながら存在していません。</p>\n";


	}else{

		print "            <p>あなたが検索したデベロッパーツールの一覧は以下の内容です。</p>\n";


		print "            <p>件名をクリックすると、デベロッパーツールの詳細情報を確認できます。<br>\n";
		print "            </p>\n";


		print "<table border=1  bgcolor=#FFFFFF bordercolor=#FF6600 > \n";
		print " <tr> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " ジャンル \n";
		print " </td> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " No. \n";
		print " </td> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " 登録日付 \n";
		print " </td> \n";
		print " <td align=center bgcolor=#D9FFD9> \n";
		print " 件名 \n";
		print " </td> \n";
		print " </tr> \n";


		$r=0;
		while($ref = $sthu->fetchrow_hashref()) {


			$r++;

	        	$OderID = $ref->{'ODERID'};
	        	$Dmsubject = $ref->{'DMSUBJECT'};
	        	$Odersts = $ref->{'ODERSTS'};
	        	$Dmcount = $ref->{'DMCOUNT'};


			$DtjanruID = $ref->{'DTJANRUID'};


	        	$Nkyymd = $ref->{'NKYYMD'};
	        	$Nkytim = $ref->{'NKYTIM'};

			$PistrDTJANRUID=$DtjanruID;
			SQL_CHK_6411_DTJANRUID();
			if ($intRet eq 0){
				print "ジャンル登録されておりません。 <br>\n";
			}else{
				$ref = $sth->fetchrow_hashref();
		        	$Dtjanrunam = $ref->{'DTJANRUNAM'};
			}

			$PistrTRIMSTR = $Dmsubject;
			COV_TRIMSTR();
			$Dmsubject=$PistrTRIMSTR;


			$PistrTAGSTR = $Dmsubject;
			COV_TAGSTR();
			$TDmsubject=$PistrTAGSTR;




		#性別が男だったら、青
		#性別が女だったら、赤
		#性別が不明だったら、黄色になります。



			
			if ($Sexnam eq '男'){


				$Mbgcolor='#87CEFA';

				$MFfont='#0000FF';
				$MBfont='#000000';

			}elsif ($Sexnam eq '女'){

				$Mbgcolor='#FFE6F0';

				$MFfont='#FF0000';
				$MBfont='#000000';

			}else{

				$Mbgcolor='#FFFAF0';

				$MFfont='#FF00FF';
				$MBfont='#000000';

			}



			print " <tr> \n";
			print " <td bgcolor=\"$Mbgcolor\" > \n";
			print " <font color=\"$MFfont\"> $Dtjanrunam </font>\n";
			print " </td> \n";
			print " <td bgcolor=\"$Mbgcolor\" > \n";
			print " <font color=\"$MFfont\"> $OderID </font>\n";
			print " </td> \n";
			print " <td bgcolor=\"$Mbgcolor\" > \n";
			print " <font color=\"$MFfont\"> $Nkyymd $Nkytim  </font>\n";
			print " </td> \n";
			print " <td> \n";
			print " <a href=\"$PCCGINAME_00?SC=DSP_DTMEMBTRKDTL&ODERID=$OderID&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\">$TDmsubject </a>\n";
			print " </td> \n";

			#print " <td> \n";
			#if ($MembID eq $FROMMembID){
			##自分のものは、リンクをはずします。
			#	print " <font size=2>あなたのです</font> \n";
			#}elsif ($MembID eq ''){
			##ゲストです
			#	print " <font size=1>ゲストで検索</font><br> \n";
			#	#print " <a href=\"$PCCGINAME_00?SC=IS&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" ><font size=2>メールを送るには登録してね</font></a> \n";
			#	print " <a href=\"$PCCGINAME_00?SC=IS&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\" ><font size=2>メールを送るには登録してね</font></a> \n";
			#}else{
			#	print " <a href=\"$PCCGINAME_00?SC=DSP_DTMEMBNGEMAIL&ODERID=$OderID&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID\"  target=\"_blank\"><font size=2>ルール違反通知 </font></a>\n";
			#}
			#print " </td> \n";

			print " </tr> \n";


		}

		print "</table> \n";

	}






	print "</td>\n";
	print "</tr>\n";
	print "</table>\n";


	###print "<INPUT TYPE=hidden NAME=MAXSEQ value=$r >";


	#何件ごとに出すのか？
	print "<INPUT TYPE=hidden NAME=MAXSEQ value=\"$Maxseq\" >";

	#最初の検索で、最大で何件あるかを保持します。
	print "<INPUT TYPE=hidden NAME=MAXSEQ22 value=\"$Maxseq22\" >";

	$Sjyoken1=$OderID;
	$Sjyoken2='';


	#最後の条件を抜き出す
	print "<INPUT TYPE=hidden VALUE =\"$Sjyoken1\"  NAME=\"SJYOKEN1\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$Sjyoken2\"  NAME=\"SJYOKEN2\" >\n";


	#$Sqlget=$ls_sql1;
	#$Recget=$intRet;







	#print "<table width =450 border=0 >\n";
	#print "<tr><td>\n";
	#print "この検索条件で、ＯＫならば次へを押してください。<br>\n";
	#print "</td></tr>\n";
	#print "</table >\n";


	#print "<table width =450 border=0 >\n";
	#print "<tr><td>\n";
	#print "<font size=1>実行したＳＱＬログ：$Sqlget</font><br>\n";
	#$PistrTAGSTR = $Sqlget;
	#COV_TAGSTR();
	#$TSqlget=$PistrTAGSTR;
	#print "<input type=hidden  value=\"$TSqlget\"><br>\n";
	#print "</td></tr>\n";
	#print "</table >\n";

	#print "<table width =450 border=0 >\n";
	#print "<tr><td>\n";
	#print "<font size=4 color=#0000FF>件数：$Recget</font><br>\n";
	#print "</td></tr>\n";
	#print "</table >\n";


	#print "<table width =450 border=0 >\n";
	#print "<tr><td>\n";
	#print "この検索条件で、ＯＫならば次へを押してください。<br>\n";
	#print "リストで一覧表示いたします。<br>\n";
	#print "</td></tr>\n";
	#print "</table >\n";


	#print "</td>\n";
	#print "</tr>\n";
	#print "</table>\n";

	print "<center>\n";

	#１ページあたりの表示件数で、現在のレコード番号を取得します。
	#最大件数より小さい場合は、次の表示を実行します。
	if ($Maxseq22 > $Maxseq*$Maxseq24  and $rflg eq 0){

		print "<input type=\"submit\" name=\"Submit3\" value=\"次の $Maxseq件を表\示\">     \n";

	}

	#print "<INPUT TYPE=button NAME=AEnd VALUE=ユーザールームに戻る onClick=doIt('DSP_ANMMAINMENU','')>\n";

	if ($MembID eq ''){
	}else{
		print "<INPUT TYPE=button NAME=AEnd VALUE=検索に戻る onClick=doIt('DSP_DTMEMBKENSAK','')>\n";
	}

	#ページをインクリメント
	$Maxseq24++;

	#ページ
	print "<INPUT TYPE=hidden NAME=MAXSEQ24 value=\"$Maxseq24\" >";


	##ただし、分析用では、セッティング不可
	#if (length($InmembID) eq 0){
	#}else{
	#	print "<INPUT TYPE=button NAME=Add VALUE=次へ onClick=doIt('DSP_DTMEMBKENSAKOKINS','next')>\n";
	#}

	###print "<INPUT TYPE=button NAME=AEnd VALUE=終了 onClick=doIt('DSP_DTMEMBKENSAKOK','end')>\n";

	if ($Maxseq24 >2){
		print "<INPUT TYPE=button NAME=AEnd VALUE=戻る  onClick=history.go(-1)>\n";
	}

	print "</center>\n";

	#	print "            <p><font size=2 color=#FF0000>これは、不適切、プライバシーの侵害などがあるものを見つけられた場合は、「ルール違反通知」をご利用ください。<br>\n";
	#	#print "            個人のプライバシーを守り、ご利用の皆様が快適にサービスを利用できる安全なシステムです。<br><br>\n";
	#	#print "            また、「ルール違反通知」を <b>だれが行ったかは、わかりません</b> のでご安心下さい。<br><br>\n";
	#	print "            「ルール違反通知」によって、管理者へ通報メールされ、適切でないと管理者側で判断した場合、無条件に削除されます。<br>\n";
	#	print "            <b><font size=2 color=#0000FF>皆様のご協力のもとで、このサイトは運営されておリます。ご協力、ありがとうございます。</b></font></font></p>\n";

	print "              <center>\n";

	print "                        検索しない場合は、このページは、このまま閉じてください。\n";
	print "              </center>\n";

	print "</FORM>\n";


	print "</body>\n";
	print "</HTML>\n";


}
1;

