#!/usr/local/bin/perl
##########################################
#  ユーザー登録確認表示  2000.06.04
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_MEMBSYOHIN {

	#入会日付と入会時刻をキーにメンバーであるかのチェックをします。


	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	$PistrNKYYMD = $XNkyymd;		  
	$PistrNKYTIM = $XNkytim;		  
	#DUPユーザーのﾁｪｯｸ
	CHK_RGMMEMB();





	print "Content-type: text/html\n\n";


	#ヘッダ表示
	require "$PCMOJPATH/DSP/DSP_HEAD2.CGI";
	DSP_HEAD2();









	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doIt3(stcall,act,ac2)\n";
	print "{\n";
	print "	document.Form.ODERID.value = act;\n";
	print "	document.Form.SEQID.value = ac2;\n";
	print "	document.Form.AC.value = \"\" ;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";



	print " <table width=\"90%\" border=\"1\" align=\"center\" cellpadding=\"0\" cellspacing=\"0\" bordercolor=\"#009900\">\n";
	print "  <tr>\n";
	print "    <td>\n";
	print "	<table width=\"100%\" border=\"0\" >\n";
	print "        <tr> \n";
	print "          <td> \n";
	print "\n";
	print "\n";

	print "当選なされました賞品を事務局より発送する為には、お送り先のご住所の情報が必要です。\n";
	print "ご住所のご登録がお済で無い場合は、「<a href=\"$PCCGINAME_00?yID=$sec$mon$mday&SC=DSP_MEMBTRKUPD&x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&z=$sec$hour$mon$min$mday$year$Ipnam\"><font size=\"2\" >登録情報変更</font></a>」よりご登録をお願い致します。\n";
	print "住所情報に不備がございますと、賞品の発送を行うことが出来ない場合がございます。\n";
	print "<br />\n";

	print "            <FORM action=$PCCGINAME_00 method=POST name=Form>\n";
	print "              <input type=\"hidden\" name=AC value=\"\" >\n";
	print "              <input type=\"hidden\" name=SC value=\"DSP_MEMBSYOHINDTL\" >\n";
	print "              <input type=\"hidden\" name=MEMBID value=\"$MembID\" >\n";
	print "              <input type=\"hidden\" name=OYAMEMBID value=\"$OyamembID\" >\n";
	print "              <input type=\"hidden\" name=\"SYID\" value=\"$SyID\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkyymd\"  name=\"NYMD\" >\n";
	print "              <input type=\"hidden\" value =\"$XNkytim\"  name=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";

	print "              <input type=\"hidden\" name=\"ODERID\" value=\"\" >\n";
	print "              <input type=\"hidden\" name=\"SEQID\" value=\"\" >\n";

	print "●最近のご当選 \n";
	SQL_CHK_6970_MEMBIDYMDTIM();
	$sthu = $sth;
	if ($intRet eq 0){
		print "            <p>ご当選履歴はありません。</p>\n";
	}else{

#print "<br><b><font color=#ff0000>★2016年6月3日より順次発送致します。<br>  \n";
#print "2016年6月中に、お客様のお手元へお届けするように計画しています。今しばらくお待ちください。<br>  </font></b>\n";

print "<br><b><font color=#ff0000>★賞品ご当選のお客様へ。</font><br>  \n";
#print "<br><b><font color=#ff0000>★2017年12月3日より順次発送致します。この度は、大きく遅れまして申\し訳ありません。<br>  \n";
##print "<br><b><font color=#ff0000>★2018年6月30日より順次発送致します。この度は、大きく遅れまして申\し訳ありません。<br>  \n";
#print "<br><b><font color=#ff0000>★2020年5月18日より順次発送致します。この度は、大きく遅れまして申\し訳ありません。<br>  \n";
##print "<br><b><font color=#ff0000>★2020年4月5日より順次発送致します。この度は、大きく遅れまして申\し訳ありません。<br>  \n";
#print "4月発送を予\定しておりましたが、コロナにつき再送も見合わせておりました。<br>  </font></b>\n";
##print "2018年3月中に、お客様のお手元へお届けするように計画しています。今しばらくお待ちください。<br>  </font></b>\n";
##print "2018年6月までに、お客様のお手元へお届けするように計画しています。今しばらくお待ちください。<br>  </font></b>\n";
#print "今しばらくお待ちください。<br>  </font></b>\n";


print "<br><b><font color=#ff0000>★2022年6月3日より順次発送致します。<br>  \n";
print "2022年7月中に、お客様のお手元へお届けするように計画しています。今しばらくお待ちください。<br>  </font></b>\n";
print "今しばらくお待ちください。<br>  </font></b>\n";

		print "<table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"2\" bordercolor=#009900 bgcolor=\"#FFFFFF\" > \n";
		print " <tr> \n";
		print " <td align=center bgcolor=#009900 width=\"20%\"> \n";
		print " <font size=\"3\" color=#FFFFFF><b>日付 </b></font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#009900 width=\"60%\"> \n";
		print " <font size=\"3\" color=#FFFFFF><b>賞品 </b></font>\n";
		print " </td> \n";
		print " <td align=center bgcolor=#009900 width=\"20%\"> \n";
		print " <font size=\"3\" color=#FFFFFF><b>賞品発送依頼 </b></font>\n";
		print " </td> \n";
		print " </tr> \n";

		while($ref = $sthu->fetchrow_hashref()) {


			$r++;

	        	$OderID = $ref->{'ODERID'};
	        	$SeqID = $ref->{'SEQID'};
	        	$Vp = $ref->{'VP'};
	        	$Mosts = $ref->{'MOSTS'};
	        	$Tkrvpnam = $ref->{'TKRVPNAM'};
	        	$Trkymd = $ref->{'TRKYMD'};
	        	$Trktim = $ref->{'TRKTIM'};

			$PistrTAGSTR = $Tkrvpnam;
			COV_TAGSTR();
			$TTkrvpnam=$PistrTAGSTR;

			$Strymd=substr($OderID,0,4).'年'.substr($OderID,4,2).'月度';

			print " <tr> \n";
			print "  <td> \n";
			print "$Strymd \n";
			print "  </td> \n";
			print "  <td> \n";
			print "$TTkrvpnam \n";
			print "  </td> \n";
			print "  <td> \n";

			if ($Mosts eq 0){
				print "<input type=button  value=\"送付申\請する\" name=bsubmit onClick=doIt3('DSP_MEMBSYOHINDTL','$OderID','$SeqID'); \n";
				print "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
				print ">\n";
			}elsif ($Mosts eq 2){
				print "送付申\請済み \n";
			}elsif ($Mosts eq 4){
				print "発送済み \n";
			}else{
				print "キャンセル、または無効 \n";

			}
			print "  </td> \n";
			print " </tr> \n";



		}

		print "</table> \n";

	}

	print "		      </form>\n";
	print "</td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "	</td>\n";
	print "  </tr>\n";
	print "</table>\n";
	print "\n";



	#フッタ表示
	require "$PCMOJPATH/DSP/DSP_FUTTA2.CGI";
	DSP_FUTTA2();

}
1;
