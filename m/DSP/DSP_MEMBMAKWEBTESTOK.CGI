#!/usr/local/bin/perl
##########################################
#  ユーザーＷＥＢＱＡＣ表示  2000.03.11
#
#	引数 IN   なし
#	引数 OUT  $intRet
#	
#	備考  
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub DSP_MEMBMAKWEBTESTOK {

	$Maxrec = $in{'MAXREC'};
	$Secnam = $in{'SECNAM'};
	$SbtID = $in{'SBTID'};
	$Monsyunam = $in{'MONSYUNAM'};
	$Seqq0001 = $in{'SEQQ0001'};
	$Kbn0001 = $in{'KBN0001'};
	$Seqs0001 = $in{'SEQS0001'};
	$Point0001 = $in{'POINT0001'};
	$Txt0001 = $in{'TXT0001'};
	$Txt00010001 = $in{'TXT00010001'};
	$Id00010001 = $in{'ID00010001'};
	$Txt00010002 = $in{'TXT00010002'};
	$Id00010002 = $in{'ID00010002'};
	$Txt00010003 = $in{'TXT00010003'};
	$Id00010003 = $in{'ID00010003'};
	$Txt00010004 = $in{'TXT00010004'};
	$Id00010004 = $in{'ID00010004'};
	$Txt00010005 = $in{'TXT00010005'};
	$Id00010005 = $in{'ID00010005'};
	$Kst00010000 = $in{'KST00010000'};
	$Kst00010001 = $in{'KST00010001'};
	$Kst00010002 = $in{'KST00010002'};
	$Seqr0001 = $in{'SEQR0001'};
	$Allpoint = $in{'ALLPOINT'};
	$Gokakupoint = $in{'GOKAKUPOINT'};



	SQL_CHK_8020_MAXDSPCNT();
	if ($intRet eq 0){
	#メンバー該当なし
	       	$Dspcnt = 0;

	}else{
	#検索ＯＫ

		$ref = $sth->fetchrow_hashref();
	       	$Dspcnt = $ref->{'MAXDSPCNT'};
	}


	if ($ActionCD eq 'SMP'){

	}else{

		#引数に値をセット
		$PistrMEMBID = $MembID;		  
		$PistrNKYYMD = $XNkyymd;		  
		$PistrNKYTIM = $XNkytim;		  
		#DUPユーザーのﾁｪｯｸ
		CHK_ANMMEMB();

		
$MembID=$PCMAKWEBTEST_SEL;
$MakmembID=$PCMAKWEBTEST_SEL;

		SQL_DEL_8020_MONSYUIDMAKMEMBID();


		$PistrMONSYUID=$MonsyuID;
		$PistrMAKMEMBID=$MakmembID;
		SQL_CHK_8020_MONSYUIDMAKMEMBID();


		$sthm = $sth;
		if ($intRet eq 0){
		#ＮＧ

		}


		SQL_INS_8020_MONSYUIDMAKMEMBID();


		SQL_DEL_8010_MONSYUIDMAKMEMBID();
		SQL_DEL_8080_MONSYUIDMAKMEMBID();
		SQL_DEL_8090_MONSYUIDMAKMEMBID();
		SQL_DEL_8100_MONSYUIDMAKMEMBID();


		$PistrMONSYUID=$MonsyuID;
		$PistrMAKMEMBID=$MakmembID;
		SQL_CHK_8010_MONSYUIDMAKMEMBID();
		$sthm = $sth;
		if ($intRet eq 0){
		#ＮＧ

		}


		$r=0;
		while ($r<$Maxrec)
		{
			$rec='';
			$r++;
			$rr = substr($r+10000,1,4);
			#HTML上は、シーケンスとして名前付けされているが、値はQUESIDやSELIDである



			#シーケンス問題
			@Fields = ('SEQQ'.$rr);
			foreach (@Fields) {
			$QuesID = $in{$_};
			}

			#シーケンス選択肢
			@Fields = ('SEQS'.$rr);
			foreach (@Fields) {
			$SelID = $in{$_};
			}

			#ポイント
			@Fields = ('POINT'.$rr);
			foreach (@Fields) {
			$Point = $in{$_};
			}

			#問題文
			@Fields = ('TXT'.$rr);
			foreach (@Fields) {
			$Questext = $in{$_};
			}

			#カテゴリ
			@Fields = ('KBN'.$rr);
			foreach (@Fields) {
			$KbnID = $in{$_};
			}

			##問題文解説
			#@Fields = ('KST'.$rr);
			#foreach (@Fields) {
			#$Queskst = $in{$_};
			#}


			#$PistrSINGQSTR=$Questext;
			#COV_SINGQSTR();
			#$Questext=$PistrSINGQSTR;


			#解答を追加する
			SQL_INS_8010_MONSYUIDMAKMEMBID();


			#問題文を追加する
			SQL_INS_8080_MONSYUIDMAKMEMBID();



			#問題解説文を追加する
			$rrr=-1;
			while (1)
			{
				$rec='';
				$rrr++;
				$rrrr = substr($rrr+10000,1,4);
				#HTML上は、シーケンスとして名前付けされているが、値はQUESIDやSEQIDである
				#シーケンス選択肢
				@Fields = ('KST'.$rr.$rrrr);
				foreach (@Fields) {
				$Queskst = $in{$_};
				}
				if (length($Queskst) eq 0 ) {
					last;
				}

				#$PistrSINGQSTR=$Queskst;
				#COV_SINGQSTR();
				#$Queskst=$PistrSINGQSTR;


				#問題解説文を追加する
				SQL_INS_8100_MONSYUIDMAKMEMBID();


			}


			#選択肢文を追加する
			$rrr=0;
			while (1)
			{
				$rec='';
				$rrr++;
				$rrrr = substr($rrr+10000,1,4);
				#HTML上は、シーケンスとして名前付けされているが、値はQUESIDやSELIDである
				#シーケンス選択肢
				@Fields = ('ID'.$rr.$rrrr);
				foreach (@Fields) {
				$QSSelID = $in{$_};
				}
				@Fields = ('TXT'.$rr.$rrrr);
				foreach (@Fields) {
				$Seltext = $in{$_};
				}
				@Fields = ('KST'.$rr.$rrrr);
				foreach (@Fields) {
				$Seltextkst = $in{$_};
				}
				if (length($QSSelID) eq 0 ) {
					last;
				}


				#$PistrSINGQSTR=$Seltext;
				#COV_SINGQSTR();
				#$Seltext=$PistrSINGQSTR;

				#シングルクォーテーション対応
				#$PistrCovStr = $Seltext;
				#Cov_StrSinglequt();
				#$Seltext = $PostrCovStr;

				#選択肢文を追加する
				SQL_INS_8090_MONSYUIDMAKMEMBID();

			}

		}




		#ユーザーメルマガの場合は、メルマガマスタに追加する  10 初回 20 前回 30 廃止
		if($SbtID eq '7002'){
			#前回の問題と今回の問題が同じである場合は、以下の更新処理を行わない

			#データチェック
			$PistrMONSYUID=$MonsyuID;
			$PistrMAKMEMBID=$MakmembID;
			$PistrMGMGSTS='10';
			SQL_CHK_9020_MONSYUIDMAKMEMBID();



			if ($intRet eq 0) {

				#前回の問題を廃止にする
				SQL_UPD_9020_30();

				#初回の問題を前回にする
				SQL_UPD_9020_20();

				#追加する(初回となる）
				$Mgteststs='10';
				SQL_INS_9020_SECID();

			}
		}

	}

	print "Content-type: text/html\n\n";
	print "<html><head><title></title>\n";
	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doIt(stcall,act)\n";
	print "{\n";
	print "	document.Form.Action.value = act;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";
	print "</head>\n";
	print "<body>\n";
	print "<FORM ACTION=$PCCGINAME_00 METHOD = POST NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=Action >\n";
	print "<INPUT TYPE=hidden NAME=SC >\n";
	print "<INPUT TYPE = hidden  VALUE = $MembID  NAME = MEMBID >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	print "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";
	print "	<h2 align=center><img border=0 src=$PCIMAGFILE/toplogo.gif></h2>\n";
	print "<h2>ありがとうございました。問題登録が完了しました。</h2>\n";
	print "<br>\n";
	print "<br>\n";
	print "①問題集ＩＤ　　： $MonsyuID <br>\n";
	print "②問題集名　　　： $Monsyunam <br>\n";
	print "③メンバーＩＤ　： $MembID <br>\n";
	print "④登録日　　　　： $Trkymd <br>\n";
	print "⑤登録時刻　　　： $Trktim <br>\n";
	print "<br>\n";
	print "<br>\n";
	if ($MakmembID eq $PCSYSTEMUSER_10){
	#サンプル問題のとき
		print "<a href=http://megajapan.com/m/mailcom/websample2.htm >\n";
		print " <font color=#FF0000  size=5>では、メールマガジンを作成する流れを見てみましょう。</font>\n";
		print "</a>\n";
		#print "この情報は、$Hname様の　$Email宛てに メール送信しています。\n";
	}else{
		#print "<p align=center><INPUT TYPE=button NAME=Add VALUE=戻る onClick=doIt('DSP_MCMMAINMENU','')></p>\n";
	}
	print "</FORM>\n";
	print "</body></html>\n";



}
1;

