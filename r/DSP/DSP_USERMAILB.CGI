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
sub DSP_USERMAILB {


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


	$OderID=$AC;

	print "Content-type: text/html\n\n";


##ヘッダ２を表示
	require "$PCMOJPATH/DSP/DSP_HEADF.CGI";
	DSP_HEADF();


#	print "<center><img border=0 src=$PCIMAGFILE/quiz.gif><br></center> \n";

#        print "<p align=center><font size=3 ><font color=#0000FF><b>$THname</b></font>様</font></p>\n";

	#print "ご希望のＷＥＢテストが見つかった場合、それをクリックすると<br>\n";
	#print "テストが開始できます。さあ、あなたの実力は・・・<br>\n";


	print "本日受信分は、明日まで閲覧できます。<br>\n";
	print "お早めにご確認されてください。（内容は、メールでお送りしているものとまったく同じです。）<br>\n";

	$PistrODERID=$OderID;
	SQL_CHK_UEM6080_ODERID();
	$sthm = $sth;

	$r=0;

	if ($intRet eq 0){

	        print "<p align=center><font size=3 ><font color=#0000FF><b>すでに、そのメールは削除されています</b></font></font></p>\n";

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

		$ref = $sthm->fetchrow_hashref();

        	$OderID = $ref->{'ODERID'};
        	$Emsubject = $ref->{'EMSUBJECT'};
        	$Nkyymd = $ref->{'NKYYMD'};
        	$Nkytim = $ref->{'NKYTIM'};

		$PistrTAGSTR = $Emsubject;
		COV_TAGSTR();
		$TEmsubject=$PistrTAGSTR;


		$VStrymd=$Nkyymd;
		$VStrtim=$Nkytim;

		#年月日を分割して、入力させます。
		$VStrymdnen=substr($VStrymd,0,4);
		$VStrymdmon=substr($VStrymd,4,2);
		$VStrymdday=substr($VStrymd,6,2);

		$Strymdday1=$VStrymdday+0;
		$Strymdmon1=$VStrymdmon+0;
		$Strymdnen1=$VStrymdnen+0;

		$Strweek= ('日','月','火','水','木','金','土')[&getDayOfWeek($Strymdnen1,$Strymdmon1,$Strymdday1)];

		print " <tr height=\"50\"> \n";
		print " <td bgcolor=\"$Mbgcolor\" > \n";
		print " <font color=\"$MFfont\" size=\"3\"><b>$VStrymdnen/$VStrymdmon/$VStrymdday($Strweek) $VStrtim</b></font>\n";
		print " </td> \n";
		print " <td> \n";
		print "<font size=\"3\">$TEmsubject</font>\n";
		print " </td> \n";

		print " </tr> \n";
		print "</table> \n";



		#前回のネットコネクションの内容をい取得（ネットコネクション配信予\約の内容）

		$Vmail = '';

		$PistrODERID=$OderID;
		SQL_CHK_UEM6081_ODERID();
		$Kair=0;
		while($ref = $sth->fetchrow_hashref()) {

			$Kair++;
			if ($Kair eq 1){
			}else{
				#$Vmail .= "\n";
				$Vmail .= " ";
			}

		       	$Melmagx = $ref->{'EMMELMAGX'};
			$Vmail .= "$Melmagx";

		}

		#$PistrTAGSTR = $Vmail;
		#COV_TAGSTR();
		#$Vmail=$PistrTAGSTR;

		$Melmagx=$Vmail;

		$ZMelmagx=$Melmagx;

		$TMelmagx = $Melmagx;
		#COV_TAGSTR2();
		#$TMelmagx=$PistrTAGSTR2;

		COV_WEBMAIL();

		print "<table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"2\" bordercolor=#009966 bgcolor=\"#FFFFFF\" > \n";
		print " <tr> \n";
		print " <td align=center bgcolor=#009966 width=\"100%\"> \n";
		print " <font size=\"3\" color=#FFFFFF><b>本文 </b></font>\n";
		print " </td> \n";
		print " </tr> \n";

		#print " <td> \n";
		#print "<textarea name=\"MELMAGX\" cols=\"80\" rows=\"20\"  wrap=hard>$ZMelmagx</textarea>\n";
		#print " </td> \n";

		print "                  <td > <font size=\"2\" face=\"ＭＳ ゴシック\"  color=$MBfont> \n";
		print "                    $TMelmagx<br>\n";
		print "                     </font></td>\n";

		print " </tr> \n";
		print "</table> \n";


	}


	print "<br>\n";
	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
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



sub COV_WEBMAIL {

	######メールの内容は、改行\n などのコードを交えた情報も当然可能###


	##以下は、ワーク変数に取り込み、処理

	$WStrMelmagx=$TMelmagx;
	$WStrMelmagx1='';
	$WStrMelmagx2='';

	$Kseq=0;
	$Spoint=0;
	$TLength=sub_p16strlength($WStrMelmagx);


	while(1) {
	    $Kseq++;
	    $SStr=substr($WStrMelmagx,$Spoint,1);
	    $SStr2=substr($WStrMelmagx,$Spoint,7);
	    $SLength=sub_p16strlength($SStr);

	    if ($Spoint >= $TLength  ){
	        last;
	    }
	    $Spoint=$Spoint+$SLength;


	    $WStrMelmagx1='';

	    if ($SStr2 eq 'http://' ){

	        #$Spoint=$Spoint+11;
	        $Spoint=$Spoint-2;
	        while(1) {
	            $Kseq++;
	            if ($Spoint >= $TLength  ){
	                last;
	            }

	            $Spoint=$Spoint+$SLength;
	            $SStr=substr($WStrMelmagx,$Spoint,1);

	            $SStr2=substr($WStrMelmagx,$Spoint,4);
	            $SStr3=substr($WStrMelmagx,$Spoint,2);
	            if ($SStr eq ' ' or $SStr3 eq '　' or $SStr2 eq '<br>'){
	                last;
	            }

	            $WStrMelmagx1.= $SStr;

	        }

		$WStrMelmagx3 = $WStrMelmagx1;

		$WStrMelmagx1=~ s/&/&amp;/ig;
		$WStrMelmagx1=~ s/"/&quot;/ig;
		$WStrMelmagx1=~ s/</&lt;/ig;
		$WStrMelmagx1=~ s/>/&gt;/ig;
		$WStrMelmagx1=~ s/ /&nbsp;/ig;
		$WStrMelmagx1=~ s/\t/&nbsp;&nbsp;&nbsp;&nbsp;/ig;
		$WStrMelmagx1=~ s/\n/<br>/ig;


	        $WStrMelmagx1 = "<a href=\"$WStrMelmagx3\" target=_blank> $WStrMelmagx1 </a>";

	        #$WStrMelmagx1.= $SStr."\n";

	    }else{


	        $WStrMelmagx1=$SStr;

		$WStrMelmagx1=~ s/&/&amp;/ig;
		$WStrMelmagx1=~ s/"/&quot;/ig;
		$WStrMelmagx1=~ s/</&lt;/ig;
		$WStrMelmagx1=~ s/>/&gt;/ig;
		$WStrMelmagx1=~ s/ /&nbsp;/ig;
		$WStrMelmagx1=~ s/\t/&nbsp;&nbsp;&nbsp;&nbsp;/ig;
		$WStrMelmagx1=~ s/\n/<br>/ig;


	    }

	    $WStrMelmagx2 .= $WStrMelmagx1;

	}    


	$TMelmagx=$WStrMelmagx2;



}
1;

