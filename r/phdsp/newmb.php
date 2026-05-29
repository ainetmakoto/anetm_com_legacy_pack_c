<?php
//sc=newmb
//新規登録完了画面を表示

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6000.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");


///////////////////////////////////////////



	//ＤＢ更新
	//メンバー基本情報を本登録ＤＢへ移行します。
	//require "$PCMOJPATH/DSP/CHK_KMBMEMBDATAINS.CGI";
	//CHK_KMBMEMBDATAINS();

require_once("./phdsp/chk_kmbmembdatains.php");


	if ($SudeTrkFlg == 1){

		if ($Regkbn == $PCREGKBNID_01){
		//メールアドレスのみ

			//本登録メールを配信します。
			//require "$PCMOJPATH/MAIL/MAIL_MEMBTRK01KI.CGI";
			//MAIL_MEMBTRK01KI();
		}


	}else{


		if ($Regkbn == $PCREGKBNID_01){
		////メールアドレスのみ

			//本登録メールを配信します。
			//require "$PCMOJPATH/MAIL/MAIL_MEMBTRK01.CGI";
			//MAIL_MEMBTRK01();

			require_once("./phmail/mail_membtrk01.php");
			mail_membtrk01($Email,$Hname,$url,$MembID,$Pass,$Email);

		}else{

			//本登録メールを配信します。
			//require "$PCMOJPATH/MAIL/MAIL_MEMBTRK.CGI";
			//MAIL_MEMBTRK();

			require_once("./phmail/mail_membtrk.php");
			mail_membtrk($Email,$Hname,$url,$MembID,$Pass,$Email);

		}

		//require "$PCMOJPATH/MAIL/MAIL_ISDMEMBTRK2.CGI";
		//MAIL_ISDMEMBTRK2();

		//require "$PCMOJPATH/MAIL/MAIL_ISDMEMBTRK3.CGI";
		//MAIL_ISDMEMBTRK3();

	}

	$THname=COV_TAGSTR($Hname);


/////////////////////////////////////////////



?>
