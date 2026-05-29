#!/usr/local/bin/perl
##########################################
#  ネットコネクション対象検索と設定表示  2000.01.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_MFMEMBKENSAKOK {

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
			$InputErrMsg1 = "ネットコネクション募集の件名を入力してください。";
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

	#ヘッダ表示
	DSP_HEAD();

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


	print "<center><img border=0 src=$PCIMAGFILE/netcon.gif><br></center>\n";

	print "<FORM ACTION=\"$PCSSL_20/$PCCGINAME_00\" METHOD=\"POST\" NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=AC >\n";
	print "<INPUT TYPE=hidden NAME=SC VALUE=\"DSP_MFMEMBKENSAKOK\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";

	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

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
			$Kensak .= "  ".$PCTABLE_6080.".DMSUBJECT Like '".$Dmsubject."%'";
			$Kensak .= " OR ".$PCTABLE_6080.".DMSUBJECT Like '%".$Dmsubject."%'";
			$Kensak .= " OR ".$PCTABLE_6080.".DMSUBJECT Like '%".$Dmsubject."'";
			$Kensak .= " OR ".$PCTABLE_6080.".DMSUBJECT = '".$Dmsubject."'";
			$Kensak .= ")";
		}else{
			$Kensak .= " AND ";
			$Kensak .= "(";
			$Kensak .= "  ".$PCTABLE_6080.".DMSUBJECT Like '".$Dmsubject."%'";
			$Kensak .= " OR ".$PCTABLE_6080.".DMSUBJECT Like '%".$Dmsubject."%'";
			$Kensak .= " OR ".$PCTABLE_6080.".DMSUBJECT Like '%".$Dmsubject."'";
			$Kensak .= " OR ".$PCTABLE_6080.".DMSUBJECT = '".$Dmsubject."'";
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
#				$Kensak2 .= " AND ".$PCTABLE_6083.".KSEXID = '".$PCDMFLG_01."'";
#			}else{
#				$Kensak2 .= " AND (  ".$Kensak1." ) ";
#				$Kensak2 .= " AND ".$PCTABLE_6083.".KSEXID = '".$PCDMFLG_01."'";
#			}
#		}
#
#	}else{
#		if (length($Kensak1) eq 0 ) {
#		}else{
#			if (length($Kensak2) eq 0 ) {
#				$Kensak2 .= " AND (  ".$Kensak1." ) ";
#				$Kensak2 .= " AND ".$PCTABLE_6083.".KSEXID = '".$PCDMFLG_01."'";
#			}else{
#				$Kensak2 .= " AND (  ".$Kensak1." ) ";
#				$Kensak2 .= " AND ".$PCTABLE_6083.".KSEXID = '".$PCDMFLG_01."'";
#			}
#		}
#	}
#	$Kensak1 ='';


##オプションボタン対応の性別検索
	#ここに、検索ロジックを埋め込みます。
	#現在は、固定ＳＱＬを発行

	###############ここでは、性別の検索条件を指定します

	@Fields = ('ULSEX');
	foreach (@Fields) {
	$VSexID = $in{$_};
	}

	if($VSexID != '0'){
	#チェックをつける
		

		if (length($Kensak1) eq 0 ) {
			$Kensak1 = $PCTABLE_6010.".SEXID = '".$VSexID."'";
		}
		else {
			$Kensak1 = $Kensak1." OR ".$PCTABLE_6010.".SEXID = '".$VSexID."'";
		}


	}

	$Uklst = 'ULSEX';
	print "<INPUT TYPE=hidden   NAME=$Uklst  value=\"$VSexID\">\n";

	#print "                        <INPUT TYPE=\"hidden\" NAME=\"MAXSEQ3\" value=\"$r\" >\n";



	if (length($Kensak) eq 0 ) {
		if (length($Kensak1) eq 0 ) {
		}else{
			if (length($Kensak2) eq 0 ) {
				$Kensak2 .= "  (  ".$Kensak1." ) ";
				$Kensak2 .= " AND ".$PCTABLE_6083.".KSEXID = '".$PCDMFLG_01."'";
			}else{
				$Kensak2 .= " AND (  ".$Kensak1." ) ";
				$Kensak2 .= " AND ".$PCTABLE_6083.".KSEXID = '".$PCDMFLG_01."'";
			}
		}

	}else{
		if (length($Kensak1) eq 0 ) {
		}else{
			if (length($Kensak2) eq 0 ) {
				$Kensak2 .= " AND (  ".$Kensak1." ) ";
				$Kensak2 .= " AND ".$PCTABLE_6083.".KSEXID = '".$PCDMFLG_01."'";
			}else{
				$Kensak2 .= " AND (  ".$Kensak1." ) ";
				$Kensak2 .= " AND ".$PCTABLE_6083.".KSEXID = '".$PCDMFLG_01."'";
			}
		}
	}
	$Kensak1 ='';









	###############ここでは、どこに住んでいる人の検索条件を指定します
	$r=0;
	while(1) {
		$r++;
		if ($r > $Maxseq13  ){
			last;
		}
		@Fields = ('UKADRKEN'.$r);
		foreach (@Fields) {
		$Ukchk = $in{$_};
		}

		@Fields = ('ULADRKEN'.$r);
		foreach (@Fields) {
		$VAdrkenID = $in{$_};
		}

		if($Ukchk eq 'on'){
		#チェックをつける
			

			if (length($Kensak1) eq 0 ) {
				$Kensak1 = $PCTABLE_6080.".ADRKENID = '".$VAdrkenID."'";
			}
			else {
				$Kensak1 = $Kensak1." OR ".$PCTABLE_6080.".ADRKENID = '".$VAdrkenID."'";
			}


		}

		$Ukchk2 = 'UKADRKEN'.$r;
		print "<input type=hidden name=$Ukchk2 value=\"$Ukchk\">\n";
		$Uklst = 'ULADRKEN'.$r;
		print "<INPUT TYPE=hidden NAME=$Uklst value=\"$VAdrkenID\">\n";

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





	###############ここでは、年代の検索条件を指定します
	$r=0;
	while(1) {
		$r++;
		if ($r > $Maxseq14  ){
			last;
		}
		@Fields = ('UKNENDAI'.$r);
		foreach (@Fields) {
		$Ukchk = $in{$_};
		}

		@Fields = ('ULNENDAI'.$r);
		foreach (@Fields) {
		$VNendaiID = $in{$_};
		}

		if($Ukchk eq 'on'){
		#チェックをつける
			

			if (length($Kensak1) eq 0 ) {
				$Kensak1 = $PCTABLE_6080.".NENDAIID = '".$VNendaiID."'";
			}
			else {
				$Kensak1 = $Kensak1." OR ".$PCTABLE_6080.".NENDAIID = '".$VNendaiID."'";
			}


		}

		$Ukchk2 = 'UKNENDAI'.$r;
		print "<input type=hidden name=$Ukchk2 value=\"$Ukchk\">\n";
		$Uklst = 'ULNENDAI'.$r;
		print "<INPUT TYPE=hidden NAME=$Uklst value=\"$VNendaiID\">\n";

	}
	print "                        <INPUT TYPE=\"hidden\" NAME=\"MAXSEQ14\" value=\"$r\" >\n";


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




	###############ここでは、年代の検索条件を指定します
	$r=0;
	while(1) {
		$r++;
		if ($r > $Maxseq15  ){
			last;
		}
		@Fields = ('UKBRD'.$r);
		foreach (@Fields) {
		$Ukchk = $in{$_};
		}

		@Fields = ('ULBRD'.$r);
		foreach (@Fields) {
		$VBrdID = $in{$_};
		}

		if($Ukchk eq 'on'){
		#チェックをつける
			

			if (length($Kensak1) eq 0 ) {
				$Kensak1 = $PCTABLE_6080.".BRDID = '".$VBrdID."'";
			}
			else {
				$Kensak1 = $Kensak1." OR ".$PCTABLE_6080.".BRDID = '".$VBrdID."'";
			}


		}

		$Ukchk2 = 'UKBRD'.$r;
		print "<input type=hidden name=$Ukchk2 value=\"$Ukchk\">\n";
		$Uklst = 'ULBRD'.$r;
		print "<INPUT TYPE=hidden NAME=$Uklst value=\"$VBrdID\">\n";

	}
	print "                        <INPUT TYPE=\"hidden\" NAME=\"MAXSEQ15\" value=\"$r\" >\n";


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




	###############ここでは、性格の検索条件を指定します
	$r=0;
	while(1) {
		$r++;
		if ($r > $Maxseq16  ){
			last;
		}
		@Fields = ('UKKOSEI'.$r);
		foreach (@Fields) {
		$Ukchk = $in{$_};
		}

		@Fields = ('ULKOSEI'.$r);
		foreach (@Fields) {
		$VKoseiID = $in{$_};
		}

		if($Ukchk eq 'on'){
		#チェックをつける
			

			if (length($Kensak1) eq 0 ) {
				$Kensak1 = $PCTABLE_6080.".KOSEIID = '".$VKoseiID."'";
			}
			else {
				$Kensak1 = $Kensak1." OR ".$PCTABLE_6080.".KOSEIID = '".$VKoseiID."'";
			}


		}

		$Ukchk2 = 'UKKOSEI'.$r;
		print "<input type=hidden name=$Ukchk2 value=\"$Ukchk\">\n";
		$Uklst = 'ULKOSEI'.$r;
		print "<INPUT TYPE=hidden NAME=$Uklst value=\"$VKoseiID\">\n";

	}
	print "                        <INPUT TYPE=\"hidden\" NAME=\"MAXSEQ16\" value=\"$r\" >\n";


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


	###############ここでは、ジャンルの検索条件を指定します
	$r=0;
	while(1) {
		$r++;
		if ($r > $Maxseq17  ){
			last;
		}
		@Fields = ('UKJANRU'.$r);
		foreach (@Fields) {
		$Ukchk = $in{$_};
		}

		@Fields = ('ULJANRU'.$r);
		foreach (@Fields) {
		$VJanruID = $in{$_};
		}

		if($Ukchk eq 'on'){
		#チェックをつける
			

			if (length($Kensak1) eq 0 ) {
				$Kensak1 = $PCTABLE_6080.".JANRUID = '".$VJanruID."'";
			}
			else {
				$Kensak1 = $Kensak1." OR ".$PCTABLE_6080.".JANRUID = '".$VJanruID."'";
			}


		}

		$Ukchk2 = 'UKJANRU'.$r;
		print "<input type=hidden name=$Ukchk2 value=\"$Ukchk\">\n";
		$Uklst = 'ULJANRU'.$r;
		print "<INPUT TYPE=hidden NAME=$Uklst value=\"$VJanruID\">\n";

	}
	print "                        <INPUT TYPE=\"hidden\" NAME=\"MAXSEQ17\" value=\"$r\" >\n";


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
			$Kensak .= "  ".$PCTABLE_6080.".ODERID ";
			$Kensak .= " < '".$Sjyoken1."' ";
		}else{
			$Kensak .= " AND ".$PCTABLE_6080.".ODERID ";
			$Kensak .= " < '".$Sjyoken1."' ";
		}
	}

##掲載中のステータスのみ表示します。

	if (length($Kensak) eq 0 ) {
		$Kensak .= "  ".$PCTABLE_6080.".ODERSTS ";
		$Kensak .= " = '".$PCODERSTS_60."' ";
	}else{
		$Kensak .= " AND ".$PCTABLE_6080.".ODERSTS ";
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


##検索結果のメンバーIDで、さらにネットコネクション募集登録しているメンバーで、リンクをはります。
##また、検索条件の限定ともリンクをはり、公開するを選定しているものだけを検索します。

	#最初の検索か？
	if ($Maxseq24 eq 1){

		$PistrKENSAK = $Kensak;
		SQL_CHK_6010_ALLKENSAK7();
		$sthu = $sth;

		$Maxseq22=$intRet;

		#Limitで検索を実行します。
		#何件目から何件を指定します。
		$Kenst=($Maxseq24-1)*$Maxseq;
		$PistrLIMIT="  $Maxseq ";
		$PistrKENSAK = $Kensak;
		SQL_CHK_6010_ALLKENSAK7();
		$sthu = $sth;

	}else{
		#Limitで検索を続行します。

		#Limitで検索を実行します。
		#何件目から何件を指定します。
		$Kenst=($Maxseq24-1)*$Maxseq;
		$PistrLIMIT="  $Maxseq ";
		$PistrKENSAK = $Kensak;
		SQL_CHK_6010_ALLKENSAK7();
		$sthu = $sth;

	}


	$OderID='';

	$Sqlget=$ls_sql1;
	$Recget=$intRet;



	#print "<table WIDTH=100% border=0 >\n";
	#print "<tr><td>\n";
	$rr=8;

	#乱数
	$RndmsgID = int(rand $rr);
	if ($RndmsgID eq 0 ){
	#わらう
		print "<center><img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><font size=2 color=#0000FF>「ネットコネクションで、ともだちの わっ！ひろげよう・・・フレンドフレンド・・・・お友達ゲット！！」</font></center><br>\n";
	}elsif ($RndmsgID eq 1 ){
	#ごきげんななめ
		print "<center><img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><font size=2 color=#0000FF>「ＶＣＯＮだからできる！！・・・無料！！・・・みんなで広げよう友達のわっ！」</font></center><br>\n";
	}elsif ($RndmsgID eq 2 ){
	#超ごきげんななめ
		print "<center><img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><font size=2 color=#0000FF>「年齢層も幅広い！・・・・あなたの趣向に合ったお友達ゲット！！・・・ＶＣＯＮだから安心メール交換！」</font></center><br>\n";
	}elsif ($RndmsgID eq 3 ){
	#ショック
		print "<center><img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><font size=2 color=#0000FF>「お友達ゲット！！・・・ＶＣＯＮだからできる！！・・・無料！！・・・」</font></center><br>\n";
	}elsif ($RndmsgID eq 4 ){
	#永眠
		print "<center><img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><font size=2 color=#0000FF>「ネットコネクションで、ともだちの わっ！ひろげよう・・・ＶＣＯＮだからできる！！・・・無料！！」</font></center><br>\n";

	}elsif ($RndmsgID eq 5 ){
	#えさ
		print "<center><img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><font size=2 color=#0000FF>「ＶＣＯＮだからできる！！・・・無料！！・・・フレンドフレンド・・・・お友達ゲット！！」</font></center><br>\n";
	}else{
	#しらふ
		#print "<center><img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ><font size=2 color=#0000FF>「ネットコネクションで、ともだちの わっ！ひろげよう・・・フレンドフレンド・・・・お友達ゲット！！」</font></center><br>\n";


		print "<center><MARQUEE WIDTH=100% BEHAVIOR=alternate >\n";
		print "<img border=0 src=$PCIMAGFILE/yosei".$YImagefile."a2.gif  ></MARQUEE></center><br>\n";

	}

	#print "</td></tr>\n";
	#print "</table ></center>\n";

	if ($intRet eq 0){
	#ユーザー該当なし


		print "            あなたが検索したネットコネクション募集の方は、残念ながら存在していません。<br>\n";


	}else{

		print "            あなたが検索したネットコネクション募集の方の一覧は以下の内容です。<br>\n";


		print "            件名をクリックすると、ネットコネクション募集の詳細情報を確認できます。\n";
		print "            <font size=2 color=#0000FF>メールを送りたい方のハンドル名をクリックすると、メール送信フォームが表\示されます。</font><br>\n";


		print "<table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\" bordercolor=#9966FF bgcolor=\"#FFFFFF\" > \n";
		print " <tr> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font size=\"3\" color=#FFFFFF><b>No. </b></font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font size=\"3\" color=#FFFFFF><b>ジャンル </b></font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font size=\"3\" color=#FFFFFF><b>件名 </b></font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font size=\"3\" color=#FFFFFF><b>ハンドル名 </b></font>\n";
		print " </td> \n";
		#print " <td align=center bgcolor=#9966FF> \n";
		#print " <font size=\"3\" color=#FFFFFF><b>メール環境 </b></font>\n";
		#print " </td> \n";
		#print " <td align=center bgcolor=#9966FF> \n";
		#print " <font size=\"3\" color=#FFFFFF><b>登録日付 </b></font>\n";
		#print " </td> \n";
		print " <td align=center bgcolor=#9966FF> \n";
		print " <font size=\"3\" color=#FFFFFF><b>ルール違反通知 </b></font>\n";
		print " </td> \n";
		print " </tr> \n";

		$r=0;
		while($ref = $sthu->fetchrow_hashref()) {


			$r++;

	        	$OderID = $ref->{'ODERID'};
	        	$Dmsubject = $ref->{'DMSUBJECT'};
	        	$Odersts = $ref->{'ODERSTS'};
	        	$Dmcount = $ref->{'DMCOUNT'};

			$AdrkenID = $ref->{'ADRKENID'};
			$NendaiID = $ref->{'NENDAIID'};
			$BrdID = $ref->{'BRDID'};
			$KoseiID = $ref->{'KOSEIID'};
			$SexID = $ref->{'SEXID'};

			$JanruID = $ref->{'JANRUID'};

			$Imode = $ref->{'IMODE'};

	        	$Nkyymd = $ref->{'NKYYMD'};
	        	$Nkytim = $ref->{'NKYTIM'};

			#募集元のアドレスを抜き取るためのID
	        	$FROMMembID = $ref->{'MEMBID'};


			##募集元のアドレスを抜き取るためのID
	        	#$MembID = $ref->{'MEMBID'};
			#
			#$PistrMEMBID=$MembID;
			#SQL_CHK_6010_MEMBIDALLSTS();
			#if ($intRet eq 0){
			##ユーザー該当なし
			#
			#}else{
			#	$ref = $sth->fetchrow_hashref();
			#
		        #	$Email = $ref->{'EMAIL'};
		        #	$Hname = $ref->{'HNAME'};
		        #	$Membsts = $ref->{'MEMBSTS'};
			#
			#}


		        $Email = $ref->{'EMAIL'};
		        $Hname = $ref->{'HNAME'};

			#ハンドル名を明かさないか？
		        $Khname = $ref->{'KHNAME'};
			if ($Khname eq $PCDMFLG_01){

			}else{
#				$Hname = '匿名希望';
			}




#			#ここで一旦、ログインできるか確認する
#			#引数に値をセット
#			$PistrMEMBID = $FROMMembID;		  
#			#メンバーＩＤのチェック
#			SQL_CHK_6010_MEMBIDALLSTS();
#			$sthm=$sth;
#
#			if ($intRet eq 0){
#			#無視
#
#		        	$TOEmail = '';
#		        	$TOHname = '';
#		        	$TOPass = '';
#		        	$TOYbnno = '';
#		        	$TOGp = '';
#		        	$TOVp = '';
#		        	$TOSexID = '';
#		        	$TOHemail = '';
#		        	$TOBirthdaynen = '';
#		        	$TOMonthID = '';
#		        	$TODayID = '';
#		        	$TOSyokuID = '';
#		        	$TOAdrkenID = '';
#		        	$TOOyamembID = '';
#
#			       	$TOImode = '';
#
#			}else{
#			#新規追加する
#
#				$ref = $sthm->fetchrow_hashref();
#		        	$TOEmail = $ref->{'EMAIL'};
#		        	$TOHname = $ref->{'HNAME'};
#		        	$TOPass = $ref->{'PASS'};
#		        	$TOYbnno = $ref->{'YBNNO'};
#		        	$TOGp = $ref->{'GP'};
#		        	$TOVp = $ref->{'VP'};
#		        	$TOSexID = $ref->{'SEXID'};
#		        	$TOHemail = $ref->{'HEMAIL'};
#		        	$TOBirthdaynen = $ref->{'BIRTHDAYNEN'};
#		        	$TOMonthID = $ref->{'MONTHID'};
#		        	$TODayID = $ref->{'DAYID'};
#		        	$TOSyokuID = $ref->{'SYOKUID'};
#		        	$TOAdrkenID = $ref->{'ADRKENID'};
#		        	$TOOyamembID = $ref->{'OYAMEMBID'};
#
#
#			       	$TOImode = $ref->{'IMODE'};
#
#			}
#


			$PistrJANRUID=$JanruID;
			SQL_CHK_6410_JANRUID();
			if ($intRet eq 0){
				print "ジャンル登録されておりません。 <br>\n";
			}else{
				$ref = $sth->fetchrow_hashref();
		        	$Janrunam = $ref->{'JANRUNAM'};
			}

			$PistrTRIMSTR = $Dmsubject;
			COV_TRIMSTR();
			$Dmsubject=$PistrTRIMSTR;

			$PistrTRIMSTR = $Email;
			COV_TRIMSTR();
			$Email=$PistrTRIMSTR;

			$PistrTRIMSTR = $Hname;
			COV_TRIMSTR();
			$Hname=$PistrTRIMSTR;




			$PistrTAGSTR = $Dmsubject;
			COV_TAGSTR();
			$TDmsubject=$PistrTAGSTR;

			$PistrTAGSTR = $Email;
			COV_TAGSTR();
			$TEmail=$PistrTAGSTR;

			$PistrTAGSTR = $Hname;
			COV_TAGSTR();
			$THname=$PistrTAGSTR;





			#性別を公開します。
			$Sexnam='不明';

			SQL_CHK_6310_SEXIDALLORDERSEXID();
			#件数の獲得
			$reccount = $sth->rows;
			while($ref = $sth->fetchrow_hashref()) {
		        	$SSexID = $ref->{'SEXID'};
		        	$SSexnam = $ref->{'SEXNAM'};
				if ($SSexID eq $SexID ) {
					$Sexnam=$SSexnam;
				}
				else {
				}
			}

		#性別が男だったら、青
		#性別が女だったら、赤
		#性別が不明だったら、黄色になります。



			
			if ($Sexnam eq '男'){


				$Mbgcolor='#6633FF';

				$MFfont='#FFFFFF';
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


			if ($Imode eq $PCKANKYO_10){
			#i-mode
				$Modenam=$PCKANKYONAM_10;
			}else{
				$Modenam=$PCKANKYONAM_00;
			}

			print " <tr> \n";

			print " <td bgcolor=\"$Mbgcolor\" > \n";
			print " <font color=\"$MFfont\"> $OderID </font>\n";
			print " </td> \n";

			print " <td bgcolor=\"$Mbgcolor\" > \n";
			print " <font color=\"$MFfont\"> $Janrunam </font>\n";
			print " </td> \n";

			print " <td> \n";
			print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBTRKDTL&ODERID=$OderID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\"><font size=\"3\" >$TDmsubject </font></a>\n";
			print " </td> \n";

			print " <td> \n";
			if ($MembID eq $FROMMembID){
			#自分のものは、リンクをはずします。
				print " $THname \n";
			}elsif ($MembID eq ''){
			#ゲストです
				print " $THname \n";
			}else{
				if ($Imode eq $PCKANKYO_10){
				#i-mode
					print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBISDEMAIL&ODERID=$OderID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">$THname </a>\n";
				}else{
					print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBEMAIL&ODERID=$OderID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">$THname </a>\n";
				}
			}
			print " </td> \n";

			#print " <td bgcolor=\"$Mbgcolor\" > \n";
			#print " <font color=\"$MFfont\"> $Modenam </font>\n";
			#print " </td> \n";
			#print " <td bgcolor=\"$Mbgcolor\" > \n";
			#print " <font color=\"$MFfont\"> $Nkyymd $Nkytim  </font>\n";
			#print " </td> \n";

			print " <td> \n";
			if ($MembID eq $FROMMembID){
			#自分のものは、リンクをはずします。
				print " <font size=2>あなたの募集です</font> \n";
			}elsif ($MembID eq ''){
			#ゲストです
				print " <font size=1>ゲストで検索</font><br> \n";
				#print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=IS&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" ><font size=2>メールを送るには登録してね</font></a> \n";
				print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=IS&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\" ><font size=2>メールを送るには登録してね</font></a> \n";
			}else{
				print " <a href=\"$PCSSL_20/$PCCGINAME_00?SC=DSP_MFMEMBNGEMAIL&ODERID=$OderID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\"><font size=2>ルール違反通知 </font></a>\n";
			}
			print " </td> \n";

			print " </tr> \n";


		}

		print "</table> \n";

	}

	print "<center><font size=2 color=#0000FF>件数：$Maxseq22</font> です。  \n";
	print "<font size=2 color=#0000FF>$Maxseq24 ページ目を表\示しています。</font><br></center>\n";





	#print "</td>\n";
	#print "</tr>\n";
	#print "</table>\n";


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
	print "<INPUT TYPE=button NAME=AEnd VALUE=検索に戻る onClick=doIt('DSP_MFMEMBKENSAKROOM','')>\n";

	#ページをインクリメント
	$Maxseq24++;

	#ページ
	print "<INPUT TYPE=hidden NAME=MAXSEQ24 value=\"$Maxseq24\" >";


	##ただし、分析用では、セッティング不可
	#if (length($InmembID) eq 0){
	#}else{
	#	print "<INPUT TYPE=button NAME=Add VALUE=次へ onClick=doIt('DSP_MFMEMBKENSAKOKINS','next')>\n";
	#}

	###print "<INPUT TYPE=button NAME=AEnd VALUE=終了 onClick=doIt('DSP_MFMEMBKENSAKOK','end')>\n";

	if ($Maxseq24 >2){
		print "<INPUT TYPE=button NAME=AEnd VALUE=戻る  onClick=history.go(-1)>\n";
	}

	print "</center>\n";

		print "            <p><font size=2 color=#FF0000>これは、不適切、プライバシーの侵害などがあるものを見つけられた場合は、「ルール違反通知」をご利用ください。<br>\n";
		#print "            個人のプライバシーを守り、ご利用の皆様が快適にサービスを利用できる安全なシステムです。<br><br>\n";
		#print "            また、「ルール違反通知」を <b>だれが行ったかは、わかりません</b> のでご安心下さい。<br><br>\n";
		print "            「ルール違反通知」によって、管理者へ通報メールされ、適切でないと管理者側で判断した場合、無条件に削除されます。<br>\n";
		print "            <b><font size=2 color=#0000FF>皆様のご協力のもとで、このサイトは運営されておリます。ご協力、ありがとうございます。</b></font></font></p>\n";

	print "              <center>\n";

	print "                        検索しない場合は、このページは、このまま閉じてください。\n";
	print "              </center>\n";

	print "</FORM>\n";

	#フッタ表示
	DSP_FUTTA();


}
1;

