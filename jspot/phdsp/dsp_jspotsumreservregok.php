<?PHP require_once "pageHead.php";?>
<?PHP require_once "pageNavigation.php";?>

<!-- Contents Start -->

<?PHP


require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_RESERV_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_RESERV_KHN
require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

require_once(LB_SQLPATH."/$PC_strRDB_Database/phsql/SQLJSP1012.php"); //HTL_HOTELOP_KHN

$InputErrMsg1="";
$InputErrMsg2="";
$InputErrMsg3="";
$htmlbody = "";

//ID系のみ
$center_khn_ID=$Center_khn_ID;  //INSERT
$jspot_khn_ID=$Hotel_khn_ID;  //INSERT
$reserv_khn_ID=$Reserv_khn_ID;  //INSERT
$svstype_khn_ID=$Svstype_khn_ID;  //INSERT
$svstime_khn_ID=$Svstime_khn_ID;  //INSERT

$Pistrjspot_khn_id = $jspot_khn_ID;
$Pistrreserv_khn_id = $reserv_khn_ID;
$hki=$jspot_khn_ID;

$Syorimsg = '';
$sts=10;

	if ($AC == 'AEND') {
	//完了ボタン

        	$Syorimsg = '終了しました。';

	}else if ($AC == 'AINS') {
	//登録ボタン

	}else if ($AC == 'ADEL') {
	//削除ボタン


	}else if ($AC == 'AOK') {
	//復活ボタン

		if (strlen($kanrisu) == 0 ) {
			$InputErrMsg1 = "管理確保数がスペースです。";
			$InputErrMsg2 = "スペースは指定できません。";
			DSP_INPUTERRMSG();
		}
		if ( $kanrisu < 0 ) {
			$InputErrMsg1 = "管理確保数がマイナス値です。";
			$InputErrMsg2 = "最低 0 を入力してください。";
			DSP_INPUTERRMSG();
		}
		







////////////念のため再チェック


		//ここで、ホテル  のサービス IDをチェックする
		$PistrORDERBY  = "";
		$PistrKENSAK = "sts = '10' ";
		$PistrKENSAK .= "and jspot_khn_id = '".$jspot_khn_ID."'";
		$PistrKENSAK .= "and svstype_khn_id = '".$svstype_khn_ID."'";
		SQL_CHK_HTL1040_ALLKENSAK($PiobjRDB_Database);
		$sthtype = $sth;
		if ($intRet == 0){
		//
	             $svstypename  = "該当なし";
		     $svstypesuryo = 0;
		}else{
		//
	             $row = mysql_fetch_array($sthtype);
	             $svstypesuryo = $row['svstypesuryo'] ;
	             $svstypename  = $row['svstypename'] ;
	        }


/*
		//ここで、ホテル  のサービス IDをチェックする
		$PistrORDERBY  = "";
		$PistrKENSAK = "sts = '10' ";
		$PistrKENSAK .= "and jspot_khn_id = '".$jspot_khn_ID."'";
		$PistrKENSAK .= "and svstime_khn_id = '".$svstime_khn_ID."'";
		SQL_CHK_HTL1030_ALLKENSAK($PiobjRDB_Database);
		$sthtime = $sth;
		if ($intRet == 0){
		//
	             $svstimename  = "該当なし";
	             $svstimekbn   = "00" ;
	             $svsdtl       = "";
	             $svstimeprice = "" ;
	             $chkintime    = "00:00" ;
	             $chkouttime   = "" ;
		}else{
		//
	             $row = mysql_fetch_array($sthtime);
	             $svstimename  = $row['svstimename'] ;
	             $svstimekbn   = $row['svstimekbn'] ;
	             $svstimeprice = $row['svstimeprice'] ;
	             $svsdtl       = $row['svsdtl'] ;
	             $chkintime    = $row['chkintime'] ;
        	     $chkouttime   = $row['chkouttime'] ;
	        }

		$strtime=$chkintime;
*/
               $svstimename  = "管理確保";
               $svstimekbn   = "00" ;
               $svsdtl       = "";
               $svstimeprice = "" ;
               $chkintime    = "00:00" ;
               $chkouttime   = "" ;


		$PistrORDERBY  = "  jspot_khn_id desc";
		$PistrORDERBY .= " ,reserv_khn_id desc";

	        //$PistrKENSAK   = " sts='10' ";
        	 $PistrKENSAK = "sts in ( '10','15','17','20','22','50' )";
	        //$PistrKENSAK   .= " and concat(nkyymd,nkytim) <= '$PistrENKYYMDTIME' ";
	        $PistrKENSAK   .= " and user_khn_id <> '0000000000' ";
	        $PistrKENSAK   .= " and svstype_khn_id = '$svstype_khn_ID' ";
	        //$PistrKENSAK   .= " and svstime_khn_id = '$svstime_khn_ID' ";
	        $PistrKENSAK   .= " and strymd = '$yymd' ";


		SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
		$okyaku = $intRet;



	        //$PistrKENSAK   = " sts='10' ";
        	 $PistrKENSAK = "sts in ( '10','15','17','20','22','50' )";
	        //$PistrKENSAK   .= " and concat(nkyymd,nkytim) <= '$PistrENKYYMDTIME' ";
	        $PistrKENSAK   .= " and user_khn_id = '0000000000' ";
	        $PistrKENSAK   .= " and svstype_khn_id = '$svstype_khn_ID' ";
	        //$PistrKENSAK   .= " and svstime_khn_id = '$svstime_khn_ID' ";
	        $PistrKENSAK   .= " and strymd = '$yymd' ";


		SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
		$sthroop=$sth;
		$kanri = $intRet;

		$allyoyaku=$okyaku+$kanri;

		$Tsvstypename=COV_TAGSTR($svstypename);
		$Tsvsdtl=COV_TAGSTR($svsdtl);
		$Tsvstimename=COV_TAGSTR($svstimename);




		//可能範囲
		$kanoumin = 0;
		$kanoumax = $svstypesuryo - $okyaku ;



////////////念のため再チェック
		if ( $kanrisu > $kanoumax ) {
			$InputErrMsg1 = "管理確保数が最大値 $kanoumax を超えています。";
			$InputErrMsg2 = "最大 $kanoumax まで入力してください。";
			DSP_INPUTERRMSG();
		}


		//一旦管理していた分を削除します
		$r=0;
		while($ref = mysql_fetch_array($sthroop)) {

       			$Vjspot_khn_id   = $ref['jspot_khn_id'];
                        $Vreserv_khn_id = $ref['reserv_khn_id'];
			$Pistrreserv_khn_id = $Vreserv_khn_id;

			$PistrORDERBY  = "";
			$PistrKENSAK = "reserv_khn_id='".$Pistrreserv_khn_id."'";
			$PistrKENSAK .= " and sts='10'";
			SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
			if ($intRet == 0){
			//新規追加
		        	$Syorimsg = 'すでに削除されています。';
			}else{
				SQL_DEL_HTL1020_UNIQKEYDEL($PiobjRDB_Database);
		        	$Syorimsg = '削除しました。';
			}

		}


		$userid = '0000000000';

		$yycnt=0;
		$yoyakusu=0;
		while(1){
			$yycnt++;
			if ($yycnt > $kanrisu){
				break;
			}

			//予約を入れます
			//SQL_INS_HTL1020_UNIQKEY($PiobjRDB_Database);
	        	//$Syorimsg = '追加しました。';


		       $RndoderID= mt_rand(0, 65536);
		       $RndoderID=$RndoderID+100000;
		       //８文字マックスだった $Pass=$Trkymd.$hour.$min.$sec.$RndoderID.'fp';
		       $reservorder=$RndoderID."-".$min.$Trkymd."-".$sec.$hour;


			//$chkurl=$PCSSL_10."/m.php?sc=dsp_user_em&ck=$userid&xd=$RndoderID&ems=$min$hour$sec&resv=$reservorder";

		       //予約情報を追加します 
		       $user_khn_ID = $userid;
		       $jspot_khn_ID = $hki;
		       //$svstype_khn_ID = $svstype;
		       //$svstime_khn_ID = $svstime;
		       $strymd = $yymd;
	               $yokuday=0; //当日
	               if(strlen($strtime)>5){
	               //翌日
	                       $yokuday=1;
	                       $targetTime = strtotime(substr($yymd,0,4).'-'.substr($yymd,4,2).'-'.substr($yymd,6,2).' 00:00:00');
	                       $goraitenyoyakuday = date("Y/m/d", strtotime("+1 day"  ,$targetTime  ));
	                       $strtimem = 'ご来店予約日の★翌日'.$goraitenyoyakuday.'の'.substr($strtime,1,5); //お客様メール案内は翌日表記にしてあげる
	                       $strtime = substr((substr($strtime,1,2)+124),1,2).':00'; //DB記録は24時間法で翌日以降は24-
	               }else{
	                       $strtimem = 'ご来店予約日の'.substr($strtime,0,5); //お客様メール案内時刻
	                       $goraitenyoyakuday = date("Y/m/d", strtotime("$yymd"  ));
	               }
		       $strtim = $strtime;
		       $endymd = $Strymd;
		       $endtim = '23:00';
		       SQL_INS_HTL1020_UNIQKEY($PiobjRDB_Database);


		       $PistrKENSAK = "sts = '10' ";
		       $PistrKENSAK .= "and reservorder = '".$reservorder."'";
		       SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
		       if ($intRet == 0){
		       //
		            $username  = "該当なし";
		            echo "エラーです。(ercode:220)<br>";
		            //exit;
		       }else{
				$yoyakusu++;
			}


		}


		
        	$Syorimsg = $yoyakusu.'件を管理数確保しました。';

	}


	$AC='';

       	$reservorder    = '';
       	$reservcmnt   = '';
       	$user_khn_id   = '';
       	$svstime_khn_id   = '';
       	$svstype_khn_id   = '';
       	$jspot_khn_id   = '';
       	$reservlat   = '';
       	$reservlon   = '';
       	$reservacc   = '';
       	$strymd   = '';
       	$strtim   = '';
       	$endymd   = '';
       	$endtim   = '';


	$key_line="x=$sec&NYMD=$XNkyymd&NTIM=$XNkytim&as=$MembID&ss=$SystemID&MAXSEQ13=$Maxseq13&yymd=$yymd&z=$sec$hour$mon$min$mday$year$Ipnam&SYORIMSG=$Syorimsg";
	$Urlnam="mm.php?SC=dsp_jspotsumreservlist&$key_line";  //登録変更削除完了後の画面へ
	if ($AC == 'AEND') {
		$Urlnam="mm.php?SC=dsp_jspotsumreservlist&$key_line"; //初期画面へ戻るとき
	}


	$htmlbody .= "<br>\n";
	#$htmlbody .= "正常に処理は終了しました。\n";
	#$htmlbody .= "画面を読み込んでいます。しばらくお待ちください・・・。\n";
	$htmlbody .= "<font color=#CCCCCC>処理を行なっています。しばらくお待ちください・・・。</font>\n";
	$htmlbody .= "              <br>\n";
	#$htmlbody .= "<a href=\"$PCCGINAME_00?SC=DSP_SYSMAINMENU&$key_line\" ><font size=\"4\" color=\"#000099\">・メニューへ戻る</font></a><br>\n";
	#$htmlbody .= "<br>\n";
	#$htmlbody .= "このページは、ここまま閉じて下さい。<br>\n";
	#$htmlbody .= "<input type=\"button\" name=\"Close\" value=\"閉じる\" onClick=javascript:window.close(); \n";
	#$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#9966FF; color:#FFFFFF\"\n";
	#$htmlbody .= ">\n";

	$htmlbody .= "	<SCRIPT language=JavaScript>\n";
	$htmlbody .= " <!--\n";
	$htmlbody .= "		document.location.href = '$Urlnam';\n";
	$htmlbody .= "	//-->\n";
	$htmlbody .= "	</SCRIPT>\n";



	$htmlbody .= "<br />\n";
	$htmlbody .= "<br />\n";




	echo $htmlbody ;

?>

<?PHP require_once "phdsp/dsp_forml.php";?>

    <!-- Custom Theme JavaScript Futta -->
    <script src="js/scripts-futta.js"></script>

<!-- Contents End -->

<!-- futta -->

<?PHP require_once "pageFoot.php";?>
