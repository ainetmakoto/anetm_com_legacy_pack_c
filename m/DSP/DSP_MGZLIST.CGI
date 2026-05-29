#!/usr/local/bin/perl
##########################################
#  メールマガジンリスト表示  2000.05.30
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  stock list.htm
#  			アイネットマコト
#  			Makoto.Tsurumaru
##########################################
sub DSP_MGZLIST {



	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "\n";
	print "<head>\n";
	print "<title>メールマガジン一覧</title>\n";
	print "<meta content=text/html; charset=shift_jis http-equiv=Content-Type>\n";
	print "<meta content='Microsoft FrontPage 4.0' FrontPage 3.0 name=GENERATOR>\n";
	print "	<SCRIPT language=JavaScript>\n";
	print "	<!--\n";
	print ";\n";
	print "	function doIt(stcall,act)\n";
	print "	{\n";
	print "	document.Form.AC.value = act;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "	}\n";
	print "	//-->\n";
	print "	</SCRIPT>\n";
	print "</head>\n";
	print "\n";
	print "<body >\n";
	print "\n";
	print "<div align=center><center>\n";
	print "\n";
	print "	<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "	<INPUT TYPE=hidden NAME=AC >\n";
	print "	<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<table border=0 width=600>\n";
	print "  <tr>\n";
	print "    <td width=100%><p align=center><strong><font size=".'"'."5".'"'.">メールマガジン 確認一覧</font></strong></p> \n";
	print "      <p align=center>　</p> \n";
	print "</center> \n";
	#print "      <p align=center>　※広告のキャンセルは、広告ボタンを押してからできます。</p> \n";

	print "<br>\n";
	print "</p>\n";
	#print "<div align=center><center>\n";
	print "\n";


	#print "<h1>入金確認一覧</h1><br>\n";

#登録しているメールマガジンすべてを表示します。
	SQL_CHK_6910_ALL();
	$sthm = $sth;


	if ($intRet eq 0){
	#ＮＧ

		print "購読できるメールマガジンはありません。<br>\n";
	}
	else {

		print "<table border=0 width=700>\n";
		print "  <tr>\n";
		print "    <td width=100%><p align=center><big><strong>メールマガジン一覧表\ </strong></big></p>\n";
		print "    <p>　</p>\n";
		print "    <div align=center><center><table border=1 width=769 bordercolor=#000000 bordercolorlight=#000000 bordercolordark=#000000>\n";
		print "      <tr>\n";
		print "        <td width=5 align=center bgcolor=#D9FFD9><small>ID</small></td>\n";
		print "        <td width=15 align=center bgcolor=#D9FFD9><small>日付</small></td>\n";
		print "        <td width=15 align=center bgcolor=#D9FFD9><small>時刻</small></td>\n";
		print "        <td width=100 align=center bgcolor=#D9FFD9><small>メールマガジン</small></td>\n";
		print "        <td width=45 align=center bgcolor=#D9FFD9><small>配信数</small></td>\n";
		print "        <td width=45 align=center bgcolor=#D9FFD9><small>詳細</small></td>\n";
		print "        <td width=15 align=center bgcolor=#D9FFD9><small>抽出</small></td>\n";
		print "        <td width=15 align=center bgcolor=#D9FFD9><small>廃刊</small></td>\n";
		print "      </tr>\n";



		$r=0;
		while($ref = $sthm->fetchrow_hashref()) {

			$r++;

			#オーダー情報を取得
	        	$VMgzID = $ref->{'MGZID'};
	        	$VEmail = $ref->{'EMAIL'};
	        	$VMelmagnam = $ref->{'MELMAGNAM'};
	        	$VBigmsg = $ref->{'BIGMSG'};
	        	$VSimei = $ref->{'SIMEI'};
	        	$VUrl = $ref->{'URL'};
		       	$VHksyuki = $ref->{'HKSYUKI'};
		       	$VHkmon = $ref->{'HKMON'};
		       	$VHktue = $ref->{'HKTUE'};
		       	$VHkweb = $ref->{'HKWEB'};
		       	$VHkthu = $ref->{'HKTHU'};
		       	$VHkfri = $ref->{'HKFRI'};
		       	$VHksat = $ref->{'HKSAT'};
		       	$VHksun = $ref->{'HKSUN'};
		       	$VNkyymd = $ref->{'NKYYMD'};
		       	$VNkytim = $ref->{'NKYTIM'};

			#発行部数

			$PistrMGZID=$VMgzID;
			SQL_CHK_6017_MGZIDCOUNT();
			if ($intRet eq 0){
			       	$VHcount = 0;
			}else{
				$ref = $sth->fetchrow_hashref();
			       	$VHcount = $ref->{'HCOUNT'};
			}


			$PistrMGZID=$VMgzID;
			SQL_CHK_6037_MGZIDCOUNT();
			if ($intRet eq 0){
			       	$VFreeHcount = 0;
			}else{
				$ref = $sth->fetchrow_hashref();
			       	$VFreeHcount = $ref->{'HCOUNT'};
			}

			print "      <tr>\n";
			print "        <td width=5 align=center bgcolor=#FFFFFF><small>$VMgzID</small></td>\n";
			print "        <td width=15 align=center bgcolor=#FFFFFF><small>$VNkyymd</small></td>\n";
			print "        <td width=15 align=center bgcolor=#FFFFFF><small>$VNkytim</small></td>\n";
			print "        <td width=100 align=center bgcolor=#FFFFFF><small><a href=\"$PCCGINAME_00?SC=DSP_MGZTRK&MGZID=$VMgzID&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">$VMelmagnam</a></small></td>\n";

			print "        <td width=45 align=center bgcolor=#FFFFF><small>$VHcount <br> <font color=#FF0000> $VFreeHcount </font> </small></td>\n";

			print "        <td width=45 align=center bgcolor=#D9FFD9><small><a href=\"$PCCGINAME_00?SC=DSP_MGZDMTRKLIST&MGZID=$VMgzID&x=$now&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"  target=\"_blank\">配信予\約<br>履歴</a></small></td>\n";

			print "        <td width=15 align=center bgcolor=#FFFFFF><small><input type=button  value=抽出  name=B1  onClick=doIt('DSP_MAILHASSIN','$VMgzID')></small></td>\n";
			print "        <td width=15 align=center bgcolor=#FFFFFF><small><input type=button  value=廃刊  name=B1  onClick=doIt('DSP_MGZCAN','$VMgzID')></small></td>\n";
			


			print "      </tr>\n";

		}


		print "</table>\n";

	}


	print "</td>\n";
	print "</tr>\n";
	print "</table>\n";


	print "<INPUT TYPE=hidden NAME=MAXSEQ value=$r >";
	print "<p align=center>　</p>\n";
	print "<p align=center><input type=button value=戻る name=B1  onClick=history.go(-1)>\n";
	print "    <p>　</center></td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "    </div>\n";
	print "	</FORM>\n";
	print "</body>\n";
	print "</html>\n";


}
1;

