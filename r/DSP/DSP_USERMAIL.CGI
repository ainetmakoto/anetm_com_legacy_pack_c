#!/usr/local/bin/perl
##########################################
#  ＷＥＢテスト一覧呼び出し  1999.11.21
#
#	引数 IN   なし
#	引数 OUT  なし
#	
#	備考
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_USERMAIL {


	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();

	$PistrTRIMSTR = $Hname;
	COV_TRIMSTR();
	$Hname=$PistrTRIMSTR;


	$PistrTAGSTR = $Hname;
	COV_TAGSTR();
	$THname=$PistrTAGSTR;


	print "Content-type: text/html\n\n";


##ヘッダ２を表示
	require "$PCMOJPATH/DSP/DSP_HEADF.CGI";
	DSP_HEADF();

	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function tdSel(obj,bc){ \n";
	print "	if (!obj.contains(event.fromElement)){ \n";
	print "		obj.style.cursor = 'default'; \n";
	print "		obj.bgColor =  \"#99FFFF\"; \n";
	print "	} \n";
	#print "	document.Form.MAXSEQ8.value = obj.ID;\n";
	print "}\n";
	print "function tdUnsel(obj,bc){ \n";
	print "	if (!obj.contains(event.toElement)){ \n";
	print "		obj.style.cursor = 'default'; \n";
	print "		obj.bgColor = bc; \n";
	print "	}\n";
	print "}\n";

	print "function tdUnsel2(obj,cc){ \n";
	print "	if (!obj.contains(event.toElement)){ \n";
	print "		bb = new String(cc);\n";
	print "		obj.style.cursor = 'default'; \n";
	print "		obj.bgColor = \"#\" + bb ; \n";
	#print "		obj.bgColor = \"#CCCCCC\"; \n";
	print "	}\n";
	print "}\n";

	print "//-->\n";
	print "</SCRIPT>\n";

	print "	<FORM ACTION=$PCSSL_20/$PCCGINAME_00 METHOD = POST NAME=Form>\n";

#	print "<center><img border=0 src=$PCIMAGFILE/quiz.gif><br></center> \n";

#        print "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";

	#print "ご希望のＷＥＢテストが見つかった場合、それをクリックすると<br>\n";
	#print "テストが開始できます。さあ、あなたの実力は・・・<br>\n";


	print "本日受信分は、明日まで閲覧できます。<br>\n";
	print "お早めにご確認されてください。（内容は、メールでお送りしているものとまったく同じです。）<br>\n";

	$PistrMEMBID=$MembID;
	##SQL_CHK_UEM6080_MEMBID();
	SQL_CHK_UEM6080_MEMBIDYMDTIM();
	$sthm = $sth;

	$r=0;

	if ($intRet eq 0){
	}else{


		print "<table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"2\" bordercolor=#009966 bgcolor=\"#FFFFFF\" > \n";
		print " <tr> \n";
		print " <td align=center bgcolor=#009966 width=\"30%\"> \n";
		print " <font size=\"3\" color=#FFFFFF><b>受信日時 </b></font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#009966 width=\"70%\"> \n";
		print " <font size=\"3\" color=#FFFFFF><b>件名 </b></font>\n";
		print " </td> \n";
		print " </tr> \n";

		while($ref = $sthm->fetchrow_hashref()) {

	        	$OderID = $ref->{'ODERID'};
	        	$Emsubject = $ref->{'EMSUBJECT'};
	        	$Nkyymd = $ref->{'NKYYMD'};
	        	$Nkytim = $ref->{'NKYTIM'};

			$PistrTAGSTR = $Emsubject;
			COV_TAGSTR();
			$TEmsubject=$PistrTAGSTR;


			$VStrymd=$Nkyymd;
			$VStrtim=$Nkytim;

			$RColormod = '';
			$RColormodSub = '';

			#年月日を分割して、入力させます。
			$VStrymdnen=substr($VStrymd,0,4);
			$VStrymdmon=substr($VStrymd,4,2);
			$VStrymdday=substr($VStrymd,6,2);

			$Strymdday1=$VStrymdday+0;
			$Strymdmon1=$VStrymdmon+0;
			$Strymdnen1=$VStrymdnen+0;

			$Strweek= ('日','月','火','水','木','金','土')[&getDayOfWeek($Strymdnen1,$Strymdmon1,$Strymdday1)];

			print " <tr height=\"50\" onMouseOver=\'tdSel(this,\"$RColormodSub\");\'  onMouseOut=\'tdUnsel(this,\"$RColormodSub\");\' $RColormod> \n";
			print " <td bgcolor=\"$Mbgcolor\" > \n";
			print " <font color=\"$MFfont\" size=\"3\"><b>$VStrymdnen/$VStrymdmon/$VStrymdday($Strweek) $VStrtim</b></font>\n";
			print " </td> \n";
			print " <td> \n";
			print "<a href=\"$PCCGINAME_00?SC=DSP_USERMAILB&AC=$OderID&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&x=$sec&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\"><font size=\"3\">$TEmsubject</font></a>\n";
			print " </td> \n";

			print " </tr> \n";



		}


		print "</table> \n";

	}

	print "</FORM>\n";

	print "<br>\n";
	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form2>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC value=\"DSP_ANMMAINMENU\">\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "<center>\n";
	print "                        このページは、このまま閉じてください。\n";
#	print "<br>\n";
#	#print " <input type=\"button\" name=\"button\" value=\"戻る\"  onClick=history.go(-1)>\n";
	print "<input type=\"button\" name=\"Close\" value=\"閉じる\" onClick=javascript:window.close(); \n";
	print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
	print ">\n";
	print "</center>\n";
	print "	</FORM>\n";
	print "<br>\n";

##フッタ２を表示
	require "$PCMOJPATH/DSP/DSP_FUTTAF.CGI";
	DSP_FUTTAF();




}
1;
