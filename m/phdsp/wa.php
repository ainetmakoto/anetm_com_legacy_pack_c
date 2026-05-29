<?php
//sc=dsp_memkaiyaku
//登録解約画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6013.php");

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6970.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6972.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6050.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6052.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLWEB8010.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLWEB8020.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLWEB8030.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLWEB8040.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLWEB8080.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLWEB8090.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLWEB8100.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLWEB8120.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLSOG6140.php");

$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");




	#問題集の情報を取得します。
	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	$PistrKENSAK = " MAKMEMBID = '".$MakmembID."'";
	$PistrKENSAK.= " and MONSYUID = '".$MonsyuID."'";
	$PistrGROUPBY='';
	$PistrORDERBY="";
	$PistrLIMIT='';
	SQL_CHK_WEB8020_MONSYUIDMAKMEMBID($PiobjRDB_Database);
	$PistrKENSAK='';
	$PistrGROUPBY='';
	$PistrORDERBY='';
	$PistrLIMIT='';
	if ($intRet == 0){

		$InputErrMsg1 = "問題集が登録されていません。";
		DSP_INPUTERRMSG();
		exit;

	}


	$ref = mysql_fetch_array($sth);
       	$Maxrec = $ref['MAXREC'];
       	$Monsyunam = $ref['MONSYUNAM'];
       	$MMAllpoint = $ref['ALLPOINT'];
       	$Gokakupoint = $ref['GOKAKUPOINT'];
       	$SecID = $ref['SECID'];



##この問題を解ける期間であるかどうかを調べます

##掲載開始日付で取得することとなりました。
	$StrymdsY=$year;
	$StrymdsM=$mon;
	$StrymdsM--;
	if ($StrymdsM<1){
		$StrymdsM=12;
		$StrymdsY--;
	}
	$StrymdsY=substr($StrymdsY+10000,1,4);
	$StrymdsM=substr($StrymdsM+100,1,2);

	$Strymds=$StrymdsY.$StrymdsM.'23';

	$PistrSTRYMDS=$Strymds;
	$PistrSTRYMD=$Trkymd;
##	SQL_CHK_8020_STRYMDDESC20();
//	SQL_CHK_8120_STRYMDDESC20();
	$PistrKENSAK = " STRYMD>= '".$PistrSTRYMDS."'";
	$PistrKENSAK.= " and STRYMD <= '".$PistrSTRYMD."'";
	$PistrGROUPBY='';
	$PistrORDERBY=" STRYMD desc ";
	$PistrLIMIT=' 20 ';
	SQL_CHK_WEB8120_ALLKENSAK($PiobjRDB_Database);
	$PistrKENSAK='';
	$PistrGROUPBY='';
	$PistrORDERBY='';
	$PistrLIMIT='';

	$sthm = $sth;

	$r=0;
	$Errchk=0;
	if ($intRet == 0){
	}else{
		while($ref = mysql_fetch_array($sthm)) {

			$r++;
			if ($r>5){
				##一致する問題が無かった
				$Errchk=1;

				break;
			}

	        	$ChkMonsyuID = $ref['MONSYUID'];
	        	$ChkMakmembID = $ref['MAKMEMBID'];

			##ひとつでも一致する問題があれば、許可

			if ($ChkMonsyuID == $MonsyuID && $ChkMakmembID == $MakmembID){
				break;
			}

		}
	}

	if ($Errchk == 1){
		$InputErrMsg1 = "この問題はなくなりました。";
		DSP_INPUTERRMSG();
	}

	##月間３５問までが最大で解ける問題数
	#参加ポイントを加算する
	$PistrMEMBID=$MembID;
	SQL_CHK_WEB8040_MEMBID($PiobjRDB_Database);
	if ($intRet < 40){
	}else{

		$InputErrMsg1 = "すでに、月間で解ける問題数を超えています。翌月までお待ちください。";
		DSP_INPUTERRMSG();
	}





	#解答問題集を取得する
	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	SQL_CHK_WEB8010_MONSYUIDMAKMEMBID($PiobjRDB_Database);



	if ($intRet == 0){
		#ここでは、新規追加のみです。
		#すでに存在している場合は、更新することになります
		#この場合は、メンバＩＤを入力してもらう
		#メッセージ出力

		$InputErrMsg1 = "未登録の問題のようです。";
		DSP_INPUTERRMSG();
	}









	#ここで一旦、ログインできるか確認する
	#引数に値をセット
	$PistrMEMBID = $MembID;		  
	#メンバーＩＤのチェック
	SQL_CHK_ANM6010_MEMBIDALLSTS($PiobjRDB_Database);

    	$Loginymd = $year.$mon.$mday;
    	$Logintim = $hour.':'.$min.':'.$sec;



	if ($intRet == 0){
	#新規追加する


		#SQL_INS_6010_MEMBID();

		$InputErrMsg1 = "翌月までお待ちください。";
		DSP_INPUTERRMSG();

	}else{
	#すでに登録済みの場合は、無視


		$ref = mysql_fetch_array($sth);

        	$Email = $ref['EMAIL'];
        	$Hname = $ref['HNAME'];
        	$Pass = $ref['PASS'];
        	$Ybnno = $ref['YBNNO'];
        	$AdrkenID = $ref['ADRKENID'];
        	$Gp = $ref['GP'];
        	$Vp = $ref['VP'];
        	$Birthdaynen = $ref['BIRTHDAYNEN'];
        	$MonthID = $ref['MONTHID'];
        	$DayID = $ref['DAYID'];
        	$SexID = $ref['SEXID'];
        	$SyokuID = $ref['SYOKUID'];
        	$JyusyoID = $ref['JYUSYOID'];
        	$SyID = $ref['SYID'];
        	$Imode = $ref['IMODE'];
        	$OyamembID = $ref['OYAMEMBID'];

	       	$Login = $ref['LOGIN'];
	       	$Nkyymd = $ref['NKYYMD'];
	       	$Nkytim = $ref['NKYTIM'];

	       	$Regkbn = $ref['REGKBN'];

	}



	##メールアドレスのみでお使いの場合は、GPを10倍にアップするしかけへ誘導します
	if($Regkbn == $PCREGKBNID_01){

		#ウェブテスト
		$PCWEB_SAN = $PCWEB_SAN * 0.1;
		$PCWEB_SEI = $PCWEB_SEI * 0.1;

	}




#正解フラグ  0:間違い 1:正解
$SeikaiFlg=0;

$Hajmsg = "";
$Ansmsg = "";

	###################
	#先に結果を印字する

	$r=0;
		$r++;
		$rr = substr($r+10000,1,4);
		#HTML上は、シーケンスとして名前付けされているが、値はQUESIDやSELIDである

		//#シーケンス問題
		//@Fields = ('SEQQ'.$rr);
		//foreach (@Fields) {
		//$QuesID = $in{$_};
		//}

		$QuesID = ${'SEQQ'.$rr};

		#シーケンス選択肢
		//@Fields = ('SEQS'.$rr);
		//foreach (@Fields) {
		//$SelID = $in{$_};
		//}

		$SelID = ${'SEQS'.$rr};

		$PistrMONSYUID = $MonsyuID;
		$PistrMAKMEMBID = $MakmembID;
		$PistrQUESID = $QuesID;
		SQL_CHK_WEB8010_MONSYUIDMAKMEMBIDQUESID($PiobjRDB_Database);


		if ($intRet == 0){
			
			#問題が未登録
			$UsrSelID = 'ERR';
			$AnsSelID = 'ERR';
		
		}
		else {
			#存在すれば、判定チェックする
			//$ref = $sth->fetchrow_hashref();
			$ref = mysql_fetch_array($sth);
			$AnsSelID = $ref['SELID'];
			$AnsPoint = $ref['POINT'];
			$UsrSelID = $SelID;

			#判定
			if ($AnsSelID == $UsrSelID ) {
			#正解

				$SeikaiFlg=1;
				$Hajmsg .= "●●●●●●●●●●●●\n";
				$Hajmsg .= "●●  　正解でした  ●●\n";
				$Hajmsg .= "●●●●●●●●●●●●\n";

			}else{
				$Hajmsg .= "○○○○○○○○○○○○\n";
				$Hajmsg .= "○○    残念でした  ○○\n";
				$Hajmsg .= "○○○○○○○○○○○○\n";
			}



			#データチェック
			#選択肢文を取得する（正解に対する）
			$PistrMONSYUID = $MonsyuID;
			$PistrMAKMEMBID = $MakmembID;
			$PistrQUESID = $QuesID;
			$PistrSELID = $AnsSelID;
			SQL_CHK_WEB8090_MONSYUIDMAKMEMBIDQUESIDSELID($PiobjRDB_Database);


			if ($intRet == 0){

				$InputErrMsg3="管理者にも警告を発行しました。";
				$InputErrMsg1 = "システムエラーが発生しました。";
				$InputErrMsg2 = "管理者にご確認お願いします。";
				#$InputErrMsg1 = "選択肢を選んでねっ。";
				DSP_INPUTERRMSG();

			}
			else {
				//$ref = $sth->fetchrow_hashref();
				$ref = mysql_fetch_array($sth);
				$AnsSeltext = $ref['SELTEXT'];

			}


			#データチェック
			#選択肢文を取得する（ユーザー解答に対する）
			$PistrMONSYUID = $MonsyuID;
			$PistrMAKMEMBID = $MakmembID;
			$PistrQUESID = $QuesID;
			$PistrSELID = $UsrSelID;
			SQL_CHK_WEB8090_MONSYUIDMAKMEMBIDQUESIDSELID($PiobjRDB_Database);


			if ($intRet == 0){
				#$InputErrMsg3="管理者にも警告を発行しました。";
				#$InputErrMsg1 = "システムエラーが発生しました。";
				#$InputErrMsg2 = "管理者にご確認お願いします。";
				$InputErrMsg1 = "選択肢を選んでねっ。";
				DSP_INPUTERRMSG();

			}
			else {
				//$ref = $sth->fetchrow_hashref();
				$ref = mysql_fetch_array($sth);
				$UsrSeltext = $ref['SELTEXT'];

			}

			$Ansmsg .= " ●あなたの回答： $UsrSeltext \n";
			$Ansmsg .= " ◎  正  解  は： $AnsSeltext \n";


		}








$Quiz='';


	$PistrMAKMEMBID=$MakmembID;
	$PistrMONSYUID=$MonsyuID;
	SQL_CHK_WEB8080_MONSYUIDMAKMEMBID($PiobjRDB_Database);


	$sthmon=$sth;
	if ($intRet == 0){

	}else{

		//$ref = $sthmon->fetchrow_hashref();
		$ref = mysql_fetch_array($sthmon);

		$MonsyuID = $ref['MONSYUID'];
		$MakmembID = $ref['MAKMEMBID'];
		$QuesID = $ref['QUESID'];
		$Questext = $ref['QUESTEXT'];
		$SelID = $ref['SELID'];
		$Seltext = $ref['SELTEXT'];
		$Queskst = $ref['QUESKST'];




		$Quiz .= "$Questext\n";
		$Quiz .= "選択肢： $Seltext\n";

		$OldQuesID = $QuesID;
		while($ref = mysql_fetch_array($sthmon)) {

	        	$MonsyuID = $ref['MONSYUID'];
	        	$MakmembID = $ref['MAKMEMBID'];
	        	$QuesID = $ref['QUESID'];
	        	$Questext = $ref['QUESTEXT'];
	        	$SelID = $ref['SELID'];
	        	$Seltext = $ref['SELTEXT'];

			//$PistrTAGSTR=$Questext;
			//COV_TAGSTR();
			//$TQuestext=$PistrTAGSTR;

			$TQuestext = COV_TAGSTR($Questext);

			//$PistrTAGSTR=$Seltext;
			//COV_TAGSTR();
			//$TSeltext=$PistrTAGSTR;

			$TSeltext = COV_TAGSTR($Seltext);


			if ($OldQuesID == $QuesID){
			#同じ問題番号のとき

				$Quiz .= "選択肢： $Seltext\n";
			}else{
			#新しい問題番号が出現した


				$Quiz .= "問題です\n";
				$Quiz .= "$Questext\n";
				$Quiz .= "選択肢： $Seltext\n";

				$OldQuesID = $QuesID;
		
			}


		}


	}














$Ksanmsg='';


$Sinkiflg=0;




	#参加ポイントを加算する
	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	$PistrMEMBID=$MembID;
	SQL_CHK_WEB8040_MONSYUIDMAKMEMBID($PiobjRDB_Database);


	#ポイントを加算するかどうか？  0:加算する 1:加算しない
	$Pntlog=0;

	if ($intRet == 0){

		$Trysu = 0;

	}else {
		#すでに参加している状態である場合は、ポイントを加算しません。

		$Pntlog=1;

		#最大値をもとめる
		$MaxTrysu = 0;
		while($ref = mysql_fetch_array($sth)) {
	        	$Trysu = $ref['TRYSU'];
			if ($MaxTrysu < $Trysu) {
				$MaxTrysu = $Trysu;
			}
		}

		$Trysu = $MaxTrysu ;
		$Trysu += 1;

		$InputErrMsg1 = "すでに、この問題に解答済みです。";
		DSP_INPUTERRMSG();
		
	}




$Sinkiflg=1;
			
			$Sangp=$PCWEB_SAN;
			$Getgp=$Sangp;

			$SangpFmt=$Sangp;
			$SangpFmt=COV_NUMCONMA($SangpFmt);

			$Ksanmsg .= "参加して $SangpFmt ＧＰ\n";

			if ($SeikaiFlg == 1){
				$Seigp=$PCWEB_SEI;
				$Getgp=$Getgp+$Seigp;

				$SeigpFmt=$Seigp;
				$SeigpFmt=COV_NUMCONMA($SeigpFmt);

				$Ksanmsg .= "正解して $SeigpFmt ＧＰ\n";


			}else{
				$Seigp=0;
			}


###さらに、ツクル君のコインを持っていると、発動します！
			$Ccoin1=0;
			$PistrMEMBID=$MembID;
			$PistrGETCOINID=$PCCOINID_4000;
			SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
			if ($intRet == 0){
				$Getcoinzannow=0;
			}else{
				//$ref = $sth->fetchrow_hashref();
				$ref = mysql_fetch_array($sth);
				$Getcoinzannow = $ref['GETCOINZANNOW'];
			}

			if ($Getcoinzannow > 0){
				$Ccoin1=2;
				$SIYOUGetcoinID=$PistrGETCOINID;
			}

			$PistrMEMBID=$MembID;
			$PistrGETCOINID=$PCCOINID_4001;
			SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
			if ($intRet == 0){
				$Getcoinzannow=0;
			}else{
				//$ref = $sth->fetchrow_hashref();
				$ref = mysql_fetch_array($sth);
				$Getcoinzannow = $ref['GETCOINZANNOW'];
			}
			if ($Getcoinzannow > 0){
				$Ccoin1=5;
				$SIYOUGetcoinID=$PistrGETCOINID;
			}

			$PistrMEMBID=$MembID;
			$PistrGETCOINID=$PCCOINID_4002;
			SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
			if ($intRet == 0){
				$Getcoinzannow=0;
			}else{
				//$ref = $sth->fetchrow_hashref();
				$ref = mysql_fetch_array($sth);
				$Getcoinzannow = $ref['GETCOINZANNOW'];
			}
			if ($Getcoinzannow > 0){
				$Ccoin1=10;
				$SIYOUGetcoinID=$PistrGETCOINID;
			}

			$PistrMEMBID=$MembID;
			$PistrGETCOINID=$PCCOINID_4003;
			SQL_CHK_ANM6052_MEMBIDGETCOINID($PiobjRDB_Database);
			if ($intRet == 0){
				$Getcoinzannow=0;
			}else{
				//$ref = $sth->fetchrow_hashref();
				$ref = mysql_fetch_array($sth);
				$Getcoinzannow = $ref['GETCOINZANNOW'];
			}
			if ($Getcoinzannow > 0){
				$Ccoin1=50;
				$SIYOUGetcoinID=$PistrGETCOINID;
			}




			if ($Ccoin1 > 0){

				$PistrMEMBID=$MembID;
				$PistrGETCOINID=$SIYOUGetcoinID;
				SQL_UPD_ANM6052_GETCOINIDMEMBIDGETCOINZANNOW($PiobjRDB_Database);

				##$Coingp=$Getgp;
				##$Getgp=$Getgp+$Coingp;

				##$CoingpFmt=$Coingp;
				##$CoingpFmt=COV_NUMCONMA($CoingpFmt);

				##$Ksanmsg .= "コイン発動でさらに $CoingpFmt ＧＰ（クイズ配当２倍発動）\n";

				$GetCancegp =$Getgp*$Ccoin1;

				$Ksanmsg .= "\n";
				$Ksanmsg .= "●クイズ配当 ".$Ccoin1." 倍チャンスコイン発動\n";

				$GetgpCanceFmt=$GetCancegp;
				$GetgpCanceFmt=COV_NUMCONMA($GetgpCanceFmt);

				$Ksanmsg .= "★ボーナス計算 \n";
				$Ksanmsg .= "$Getgp GP × $Ccoin1 倍 \n";
				$Ksanmsg .= " ＝ ".$GetgpCanceFmt."ＧＰ獲得\n";


				$Getgp=$Getgp*$Ccoin1;


			}











			$GetgpFmt=$Getgp;
			$GetgpFmt=COV_NUMCONMA($GetgpFmt);

			$Ksanmsg .= "合計 $GetgpFmt ＧＰ獲得しました！\n";
			$Ksanmsg .= "※このメールと同時にＧＰ加算はされています。\n";

			$Getgpf=0+$Getgp;
##			$Gpkbn=1;
$Gpkbn=$PCGPKBNID_06;
//echo "SQL_INS_ANM6050_GETGPGPKBN(PiobjRDB_Database);st <br>\n";
			#ＧＰログ
			SQL_INS_ANM6050_GETGPGPKBN($PiobjRDB_Database);

//echo "SQL_INS_ANM6050_GETGPGPKBN(PiobjRDB_Database);ed <br>\n";

			$Addgp=$Getgpf;
			SQL_UPD_ANM6010_MEMBADDGP($PiobjRDB_Database);

			$Gp=$Getgp;

//echo "SQL_INS_WEB8040_USRANSLOG(PiobjRDB_Database); st <br>\n";
			$WWWUsrSelID=$UsrSelID;
			$SelID=$UsrSelID;
			$Point=$Gp;
			SQL_INS_WEB8040_USRANSLOG($PiobjRDB_Database);
			$UsrSelID=$WWWUsrSelID;
//echo "SQL_INS_WEB8040_USRANSLOG(PiobjRDB_Database); ed <br>\n";

			$PistrMEMBID = $MembID;		  
			SQL_CHK_ANM6010_MEMBIDALLSTS($PiobjRDB_Database);
			if ($intRet == 0){
			#新規追加する
		        	$NOWGp = 0;
		        	$NOWVp = 0;

			}else{
			#すでに登録済みの場合は、無視


				$ref = mysql_fetch_array($sth);

		        	$NOWGp = $ref['GP'];
		        	$NOWVp = $ref['VP'];
			}


			$NOWGpFmt=$NOWGp;
			$NOWGpFmt=COV_NUMCONMA($NOWGpFmt);
			$Ksanmsg .= "\n";
			#$Ksanmsg .= "現在の獲得ＧＰは $NOWGpFmt ＧＰ です。\n";


$Kaisetumsg = "";

	$Kaisetumsg .= "=■解説■==================================\n";

	#解説文を取り出す
	$PistrMONSYUID = $MonsyuID;
	$PistrMAKMEMBID = $MakmembID;
	$PistrQUESID = $QuesID;
	SQL_CHK_WEB8100_MONSYUIDMAKMEMBIDQUESID($PiobjRDB_Database);

	if ($intRet == 0){
		$Kaisetumsg .= "該当するメルマガテストは登録されておりません。 \n";
	}
	else {

		while($ref = mysql_fetch_array($sth)) {
	        	$MonsyuID = $ref['MONSYUID'];
	        	$MakmembID = $ref['MAKMEMBID'];
	        	$QuesID = $ref['QUESID'];
	        	$SeqID = $ref['SEQID'];
	        	$Queskst = $ref['QUESKST'];

			$Kaisetumsg .= "$Queskst\n";
		}
		$Kaisetumsg .= "\n";


	}





	$PistrMONSYUID=$MonsyuID;
	$PistrMAKMEMBID=$MakmembID;
	SQL_CHK_WEB8030_MONSYUIDMAKMEMBID($PiobjRDB_Database);

	if ($intRet == 0){
	#新規追加
		if ($SeikaiFlg == 1){

			$Ttlpoint = 1;
			$Hit =1;
		}else{
			$Ttlpoint = 0;
			$Hit =1;
		}

//echo "SQL_INS_WEB8030_WEBSELTKY(PiobjRDB_Database); st <br>\n";
		SQL_INS_WEB8030_WEBSELTKY($PiobjRDB_Database);
//echo "SQL_INS_WEB8030_WEBSELTKY(PiobjRDB_Database); ed <br>\n";
	}
	else {

		if ($SeikaiFlg == 1){

			$Ttlpoint = 1;
			$Hit =1;
		}else{
			$Ttlpoint = 0;
			$Hit =1;
		}


		SQL_UPD_WEB8030_WEBSELTKYADD($PiobjRDB_Database);
	}
















###独り言取得ここから
//	require "$PCMOJPATH/DSP/DSP_CMRNDOM.CGI";
//	require "$PCMOJPATH/DSP/DSP_CMRNDOM2.CGI";
//	require "$PCMOJPATH/DSP/DSP_CMRNDOM3.CGI";


//require_once("./phdsp/dsp_cmendom.php");
//require_once("./phdsp/dsp_cmendom2.php");
//require_once("./phdsp/dsp_cmendom3.php");


	#ツクル君の独り言
	#配列全体を空のリストにする
	#@HITOROGOTOOderrnd = (); 
	//splice (@HITOROGOTOOderrnd,0);
	$HITOROGOTOOderrnd;


	$HITOROGOTOsthkeisairr=0;

	SQL_CHK_SOG6140_MSGIDALL($PiobjRDB_Database);
	$sthkeisai = $sth;


	while($ref = mysql_fetch_array($sthkeisai) ) {

	       	$VMsgnam = $ref['MSGNAM'];

		$HITOROGOTOsthkeisairr++;
		//splice (@HITOROGOTOOderrnd ,$HITOROGOTOsthkeisairr,1,$VMsgnam);
		$HITOROGOTOOderrnd[$HITOROGOTOsthkeisairr]=$VMsgnam;

	}

	#ヘッダ広告
	$Vtext='';
	#フッタ広告
	$Vtext2='';


	if ($MembID == '000000000M'){
	}else if ($Imode == $PCKANKYO_10){
	#携帯
	}else{
		##スピードくじ
		$Dsp_Cmrondom2_Basyo=4;

		#広告をランダムにゲット
		//DSP_CMRNDOM();
		require_once("./phdsp/dsp_cmrndom.php");



		##アドレスをスピードくじにする
		#$PistrADCONTID=$AdcontID;
		#SQL_CHK_6190_ADCONTID();
	##アドレスをスピードくじにする
		if (strlen($AdpmembID) == 0){
		##アイネットマコト
			$PistrADCONTID=$AdcontID;
			SQL_CHK_ANM6190_ADCONTID($PiobjRDB_Database);
		}else{
		##スピードプロモーション
			$PistrADCONTID=$AdcontID;
			$PistrMEMBID=$AdpmembID;
			SQL_CHK_ADP6190_ADCONTIDMEMBID($PiobjRDB_Database);
		}

		while($ref = mysql_fetch_array($sth)) {

		       	$Url = $ref['URL'];
		}

		$Jumpurl=$Url;


	}


	$Vtextcm1=$Vtext;
	$Vtextcm2=$Vtext2;





	#ヘッダ広告
	$Vtext='';
	#フッタ広告
	$Vtext2='';


	if ($MembID == '000000000M'){
	}else if ($Imode == $PCKANKYO_10){
	}else{
		##記事中
		$Dsp_Cmrondom2_Basyo=2;

		#広告をランダムにゲット
//		DSP_CMRNDOM2();
		require_once("./phdsp/dsp_cmrndom2.php");

	}


	$BBBVtextcm1=$Vtext;
	$BBBVtextcm2=$Vtext2;






##自動広告（共通）
	#ヘッダ広告
	$Vtext='';
	#フッタ広告
	$Vtext2='';


	if ($MembID == '000000000M'){
	}else if ($Imode == $PCKANKYO_10){
	}else{
		##記事中
		$Dsp_Cmrondom2_Basyo=2;

		#広告をランダムにゲット
//		DSP_CMRNDOM3();
		require_once("./phdsp/dsp_cmrndom3.php");
	}


	$BBBADPVtextcm1=$Vtext;
	$BBBADPVtextcm2=$Vtext2;



//	require "$PCMOJPATH/DSP/DSP_CMRNDOMCLK.CGI";
//	DSP_CMRNDOMCLK();

	require_once("./phdsp/dsp_cmrndomclk.php");

	##戻り先
	$Retmail=$PCEMAIL_S400;
	$Errmail=$PCEMAIL_S400;

	$SankamembCnt++;

	#乱数
//	$RndoderID= int(rand $HITOROGOTOsthkeisairr);
	$RndoderID= mt_rand(0, $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam=$HITOROGOTOOderrnd[$RndoderID];

	#乱数
//	$RndoderID= int(rand $HITOROGOTOsthkeisairr);
	$RndoderID= mt_rand(0, $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam2=$HITOROGOTOOderrnd[$RndoderID];


	$Melmagx ='';
	$Melmagx .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$Melmagx .= "バーチャルコネクション  の「ツクル君のカルトクイズ」 $now\n";
	$Melmagx .= "   ∧\n";
	$Melmagx .= "< ●))彡   ツクル君のカルトクイズのおしらせです。 \n";
	$Melmagx .= " mm====     Home:   http://anetm.com/m/quiz.htm \n";
	$Melmagx .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	if ($Sinkiflg == 1){

		$Melmagx .= "◆ ツクル君のカルトクイズのチャレンジ！果たして正解か・・・？\n";
	}else{
		$Melmagx .= "◆ ツクル君のカルトクイズのチャレンジ！果たして正解か・・・？\n";
	}
	


	$Melmagx .= "ツクル君「 $HITOROGOTOMsgnam 」\n";
	$Melmagx .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
	$Melmagx .= "\n";

	$rr=4;

	#乱数
//	$CmRandmChkID = int(rand $rr);
	$CmRandmChkID= mt_rand(0, $rr);
	if ($CmRandmChkID == 0 ){
		##成果報酬
		$Melmagx .= "$BBBVtextcm1\n";
	}else if ($CmRandmChkID == 1 ){
		##クリック広告
		$Melmagx .= "$Melmagx2\n";
	}else if ($CmRandmChkID == 2 ){
		##クリック広告
		$Melmagx .= "$Melmagx3\n";
	}else{
		##クリック広告
		$Melmagx .= "$Melmagx1\n";
	}

	$Melmagx .= "\n";
	$Melmagx .= "$Hname 様\n";
	$Melmagx .= "こんにちは！ \n";
	$Melmagx .= "「ツクル君のカルトクイズ」ご参加、ありがとうございます。\n";
	$Melmagx .= "\n";
	$Melmagx .= "さて、ツクル君から 「ツクル君のカルトクイズ挑戦結果」のお知らせです。\n";

	$Melmagx .= "\n";
	$Melmagx .= "$Hajmsg\n";
	$Melmagx .= "\n";

	$Melmagx .= "★今回出題された問題\n";
	$Melmagx .= "\n";
	$Melmagx .= "$Quiz\n";
	$Melmagx .= "\n";
	$Melmagx .= "$Ansmsg\n";
	$Melmagx .= "$Kaisetumsg\n";
	$Melmagx .= "\n";
	$Melmagx .= "$Ksanmsg\n";
	$Melmagx .= "\n";
	$Melmagx .= "\n";
	$Melmagx .= "$Vtextcm1\n";
	$Melmagx .= "\n";
	$Melmagx .= "このメールは、「ツクル君のカルトクイズ」へ今回参加された方に、\n";
	$Melmagx .= "配信されています。\n";
	$Melmagx .= "※参加していない場合は、配信対象となりません。\n";
	$Melmagx .= "\n";
	$Melmagx .= "ツクル君「 $HITOROGOTOMsgnam2 」\n";
	$Melmagx .= "\n";
	$Melmagx .= "最後までみてくれて、ありがとう。\n";
	$Melmagx .= "それでは、また。\n";
	$Melmagx .= "\n";
	$Melmagx .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$Melmagx .= "発行元：バーチャルコネクション\n";
	$Melmagx .= "発行責任者：鶴丸\n";
	$Melmagx .= "編集スタッフ：まこりん と ツクル君ファミリー\n";
	$Melmagx .= "お問い合わせ: http://anetm.com/m/info.htm\n";
	$Melmagx .= "\n";
	$Melmagx .= "このメールは、アイネットマコトを利用して発行しています。\n";
	$Melmagx .= "お得なサービスがいっぱい！( http://anetm.com/m/ )\n";
	$Melmagx .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$Melmagx .= "$BBBADPVtextcm1\n";

	$rr=3;

	#乱数
//	$CmRandmChkID = int(rand $rr);
	$CmRandmChkID= mt_rand(0, $rr);
	if ($CmRandmChkID == 0 ){
		##成果報酬
		$Melmagx .= "$Melmagx1\n";
	}else if ($CmRandmChkID == 1 ){
		##クリック広告
		$Melmagx .= "$Melmagx2\n";
	}else{
		##クリック広告
		$Melmagx .= "$Melmagx3\n";
	}

	$Mailtitle="【VCON】ツクル君のカルトクイズ（結果） $Monsyunam ";

	$Mailbody = "";

	$Mailbody .= "$Melmagx\n";

	##$Mailbody .= "$Spdcm\n";

	$Mailfrom=$PCEMAIL_R140;

	$Mailfrom="tukurukun@anetm.com"; //php

	$MEmail=$Email;
//	require "$PCMOJPATH/MAIL/MAIL_BATMAIL.CGI";
//	MAIL_BATMAIL();
//	require_once("./phmail/mail_batmail.php");
//	mail_batmail($from, $fromname, $to, $subject, $body, $attachfile);


$from=$Mailfrom;
$fromname='(懸賞)ＶＣＯＮ事務局';
$to=$MEmail;
$subject=$Mailtitle;
$body=$Mailbody;
$attachfile='';

	require_once("./phmail/mail_batmail.php");
	mail_batmail($from, $fromname, $to, $subject, $body, $attachfile);

//php で追加する
	##メール記録用
	$ISN_EMMAILOGMailbody=$Mailbody;
//php で追加する

	##メールの記録
	$ISN_EMMAILOGOderID=$year.$mon.$mday.$hour.$min.$sec.$MembID;
	$ISN_EMMAILOGEmsubject=$Mailtitle;
	$ISN_EMMAILOGEmmelmagseq=0;
	$ISN_EMMAILOGEmmelmagx=$ISN_EMMAILOGMailbody;
	ISN_EMMAILOG($ISN_EMMAILOGOderID,$ISN_EMMAILOGEmsubject,$ISN_EMMAILOGEmmelmagseq,$ISN_EMMAILOGEmmelmagx);




	#メッセージの一覧を取得
#	$PistrMEMBID=$MembID;
#	SQL_CHK_6150_MSGIDALL();
	SQL_CHK_SOG6140_MSGIDALL($PiobjRDB_Database);

	#レコード件数の乱数で、ループして決定する
	if ($intRet == 0){
		#print "$Hname「最近・・・しけてんなー」<br>\n";
	}else{

		$VMsgnam = "最近・・・";
		$Reccount=0;
		$rr=$intRet;
		#乱数
		//$RndmsgID = int(rand $rr);
		$RndmsgID= mt_rand(0, $rr);

		while($ref = mysql_fetch_array($sth)) {
			if ($RndmsgID == $Reccount ){
		        	$VMsgnam = $ref['MSGNAM'];
			}
			$Reccount++;
		}

		//$PistrTAGSTR = $VMsgnam;
		//COV_TAGSTR();
		//$TVMsgnam=$PistrTAGSTR;

		$TVMsgnam=COV_TAGSTR($VMsgnam);

	}


//##JavaScript用
//$THname=~ s/\'/\\\'/ig;


##JavaScript用
//$THname=~ s/\'/\\\'/ig;
$WStrMelmagx1 = str_replace("'", "\\'", $THname);

$htmlbody .= "ありがとう！<br />\n";


$htmlbody .= "".$TVMsgnam."<br />\n";
//$htmlbody .= "".$ISN_EMMAILOGOderID."<br />\n";

$htmlbody .= "".$ISN_EMMAILOGEmsubject."<br />\n";


$htmlbody .= "".$to."<br />\n";
$htmlbody .= "へ解答情報を送付しました。<br />\n";

//$htmlbody .= "".$from."<br />\n";

/*

//	$htmlbody .= "Content-type: text/html\n\n";
//	$htmlbody .= "<HTML>\n";
//	$htmlbody .= "<HEAD>\n";
//	$htmlbody .= "<TITLE>バーチャルコネクション</TITLE>\n";
//	$htmlbody .= "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
//	#$htmlbody .= "<meta http-equiv=\"refresh\" content=\"10\";URL=$Url>\n";

	$htmlbody .= "<SCRIPT language=JavaScript>\n";
	$htmlbody .= "<!--\n";
	$htmlbody .= "function doSaveCookie(strobjName,obj)\n";
	$htmlbody .= "{\n";
	$htmlbody .= "   objName = strobjName;\n";
	$htmlbody .= "   objDay = 7;\n";
	$htmlbody .= "\n";
	$htmlbody .= "   objPATHName = \"/m/\";\n";
	#$htmlbody .= "   objPATHName = \"/test/m/\";\n";
	$htmlbody .= "   objDOMAINName = \"anetm.com\";\n";
	$htmlbody .= "\n";
	$htmlbody .= "   setDay = new Date();\n";
	$htmlbody .= "   setDay.setTime(setDay.getTime()+(objDay*1000*60*60*24));\n";
	$htmlbody .= "   strDay = setDay.toGMTString();\n";
	$htmlbody .= "\n";
	$htmlbody .= " \n";
	$htmlbody .= "   document.cookie = objName + \"=\" + escape(obj) + \";expires=\" + strDay + \";path=\" + objPATHName + \";domain=\" + objDOMAINName + \";\";\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "}\n";
	$htmlbody .= "\n";
	$htmlbody .= "doSaveCookie('ud','1');\n";
	$htmlbody .= "doSaveCookie('mp','');\n";
	$htmlbody .= "doSaveCookie('ad','$Jumpurl');\n";
	$htmlbody .= "doSaveCookie('gy','$GyomembID');\n";
	$htmlbody .= "doSaveCookie('oy','$AMcmmembID');\n";
	$htmlbody .= "doSaveCookie('sy','$SyozaiID');\n";
	$htmlbody .= "doSaveCookie('at','$Atarinam');\n";
	$htmlbody .= "doSaveCookie('pc','$Atarikitai');\n";
	$htmlbody .= "doSaveCookie('cn','$Sinkiflg');\n";
	$htmlbody .= "doSaveCookie('ke','$WWAUID');\n";
	$htmlbody .= "doSaveCookie('nn','$AMseqID');\n";
	$htmlbody .= "doSaveCookie('ki','$Cimg2');\n";
	$htmlbody .= "doSaveCookie('pr','0');\n";
	$htmlbody .= "doSaveCookie('em','$Email');\n";

	$htmlbody .= "doSaveCookie('hn','$THname');\n";
	$htmlbody .= "doSaveCookie('ms','$TVMsgnam');\n";

	$htmlbody .= "\n";
	$htmlbody .= "\n";


##フレームを呼び出します。

	$htmlbody .= "document.location.href = 'http://anetm.com/m/mwf.htm';\n";
	$htmlbody .= "//-->\n";
	$htmlbody .= "</script>\n";


*/

//	#$htmlbody .= "</body>\n";
//	$htmlbody .= "</HTML>\n";

$htmlbody .= "<br />\n";
$htmlbody .= "<br />\n";



///////////////////////////////////////////////////////////////////////////

$htmlheaddatatitle='詳細ページ';
require("$PCMOJPATH/phdsp/mbuserhead.php");
require("$PCMOJPATH/phdsp/mbuserfutta.php");

//携帯版ユーザーヘッダ
$htmldatas .= $htmlheaddatas;

$htmldatas .= $htmlbody;

//携帯版ユーザーフッタ
$htmldatas .= $htmlfuttadatas;

echo $htmldatas ;


?>
