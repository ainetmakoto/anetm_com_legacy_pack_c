<?php

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTYPE_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

//$Yoyakuymd = $yymd;

//$Hotel_khn_ID = $hki;

$svstypew=$svstype;
$svstimew=$svstime;

if (strlen($yymd)>0 ){
}else{
    $yymd= date("Ymd", strtotime("+0 day"  ));
}

$daystrparam=$yymd;
$daystrnowfull= date("Y/m/d", strtotime("$yymd"  ));


require_once("$PCMOJPATH/phdsp/func_string.php"); //ストリング関数
require("$PCMOJPATH/phdsp/chk_jspotlist.php");
require("$PCMOJPATH/phdsp/chk_jspotdtl.php");

$calref = 'sc=dsp_user_jspotdtl';

require("$PCMOJPATH/phdsp/dsp_head.php");

$svstype=$svstypew;
$svstime=$svstimew;


	//ここで、ホテル  のサービス IDをチェックする
	//$PistrSVSTIME_KHN_ID=$Svstime_khn_ID;
	//SQL_CHK_HTL1030_SVSTIME_KHN_ID($PiobjRDB_Database);
	$PistrKENSAK = "sts = '10' ";
	$PistrKENSAK .= "and jspot_khn_id = '".$hki."'";
	$PistrKENSAK .= "and svstype_khn_id = '".$svstype."'";
	SQL_CHK_HTL1040_ALLKENSAK($PiobjRDB_Database);
	$sthtype = $sth;
	if ($intRet == 0){
	//
             $svstypename  = "該当なし";
	}else{
	//
             $row = mysql_fetch_array($sthtype);
             $svstypesuryo = $row['svstypesuryo'] ;
             $svstypename  = $row['svstypename'] ;
        }


	//ここで、ホテル  のサービス IDをチェックする
	//$PistrSVSTIME_KHN_ID=$Svstime_khn_ID;
	//SQL_CHK_HTL1030_SVSTIME_KHN_ID($PiobjRDB_Database);
	$PistrKENSAK = "sts = '10' ";
	$PistrKENSAK .= "and jspot_khn_id = '".$hki."'";
	$PistrKENSAK .= "and svstime_khn_id = '".$svstime."'";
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
$svstimekbnname = get_1030svstimekbn($svstimekbn);




	//20180125 Start

         //さらに部屋のタイプでの空き部屋を検索します
        //$PistrKENSAK   = " sts='10' ";
	 $PistrKENSAK = "sts in ( '10','15','17','20','22','50' )";
	 $PistrKENSAK .= " and jspot_khn_id = '$hki' ";
	 $PistrKENSAK .= " and svstype_khn_id = '$svstype' ";

         if (strlen($yymd)>0){
             $PistrKENSAK .= " and strymd = '$yymd' ";
         }else{
             //デフォルトは当日 
             $PistrKENSAK .= " and strymd = '" . date("Ymd", strtotime("+0 day"  )) . "' ";
         }
	 $PistrKENSAK .= " and svstime_khn_id = '".$svstime."'";

	//プランに合わせた時刻
	 SQL_CHK_HTL1020_ALLKENSAK($PiobjRDB_Database);
	 $sth2 = $sth;
	 $PistrKENSAK = '';
         $svstype_reserv = $intRet;

	$yoyakuflg = 0; //

	if ($svstype_reserv >= $svstypesuryo ){
        	$yoyakuflg = 1; //
		$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、満室に先ほどなりました。'.'</font>';

	}else{
		$submittag =  '' . $daystrnowfull .' で予約手続き中です。';
	}
	//日付と時刻の取得
	//時間チェックは当日のみ
	$Chkyymd= date("Ymd", strtotime("+0 day"  ));
	if ($yymd == $Chkyymd){
		$Chktime = date ("H:i");
		if ($chkintime > $chkouttime){
                        //当日の予約は未来となるため売り止めなし（前日のチェックに判定をずらした）
			//if ($Chktime <= $chkintime){
			//	if ($Chktime >= $chkouttime){
			//        	$yoyakuflg = 1; //
			//		$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めに先ほどなりました。'.'</font>';
			//	}
			//}
		}else{
			if ($Chktime >= $chkouttime){
		        	$yoyakuflg = 1; //
				$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めに先ほどなりました。'.'</font>';
			}
		}
	}else if ($yymd > $Chkyymd){
		//未来の日付なら時刻関係なし
	}else{
		//過去の日付は前日なら時刻で判断する
		$Chksubyymd= date("Ymd", strtotime("-1 day"  )); //前日なら
		if ($yymd == $Chksubyymd){
			//日付と時刻の取得
			$Chktime = date ("H:i");
			if ($chkintime > $chkouttime){
				if ($Chktime >= $chkouttime){
			        	$yoyakuflg = 1; //
					$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めに先ほどなりました。'.'</font>';
				}
			}else{
		        	$yoyakuflg = 1; //
				$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めです。'.'</font>';
			}
		}else{
	        	$yoyakuflg = 1; //
			$submittag =  '<font color=#ff0000>'.'★' . $daystrnowfull .' のこのプランは、売り止めです。'.'</font>';
		}
	}

	//20180125 End





	//20180125 Start
	if ($yoyakuflg == 1 ){
	}else{



		$emailsts=0;  //メールアドレス確認フラグ 0:未確認 10:確認済み
		$chkurl="";

		$email = strtolower($email); //小文字に変換する
		$email = trim($email); //スペースをカットする 20180213

	        $sts=10;
	        $nkyymd=$Trkymd;
	        $nkytim=$Trktim;
	        $trkymd=$Trkymd;
	        $trktim=$Trktim;
	        $useremail=$email;
	        //メールアドレスがない場合は、新規に追加へ誘導します 
		$PistrKENSAK = "sts = '10' ";
		$PistrKENSAK .= "and useremail = '".$email."'";
		SQL_CHK_HTL1050_ALLKENSAK($PiobjRDB_Database);
		if ($intRet == 0){
		//
	             $userrank = 999;

	             $RndoderID= mt_rand(0, 65536);
		     $RndoderID=$RndoderID+100000;

	             //$Email='guest'.$Trkymd.$hour.$min.$sec.$RndoderID.'_freeuser@anetm.com';
	             $RndoderID= mt_rand(0, 65536);
		     $RndoderID=$RndoderID+100000;
	             //８文字マックスだった $Pass=$Trkymd.$hour.$min.$sec.$RndoderID.'fp';
	             $userpass=$RndoderID;


	             $userlastymd=$Trkymd;

	             SQL_INS_HTL1050_UNIQKEY($PiobjRDB_Database);

	             $PistrKENSAK = "sts = '10' ";
	             $PistrKENSAK .= "and useremail = '".$email."'";
	             SQL_CHK_HTL1050_ALLKENSAK($PiobjRDB_Database);
	             if ($intRet == 0){
	        	//
	                     $username  = "該当なし";
	                     echo "エラーです。(ercode:120)<br>";
	                     exit;

	             }else{
	        	//
	                     $row = mysql_fetch_array($sth);
	                     $username  = "お客様";
	                     $userid  = $row['user_khn_id'] ;
	                     $userpass  = $row['userpass'] ;
	                     $userrank  = $row['userrank'] ;
	                     $emailsts  = $row['emailsts'] ;
	             }



		}else{
		//
	             $row = mysql_fetch_array($sth);
	             $username  = "お客様";
	             $userid  = $row['user_khn_id'] ;
	             $userpass  = $row['userpass'] ;
	             $userrank  = $row['userrank'] ;
                     $emailsts  = $row['emailsts'] ;
	        }


	//ユーザーIDを記憶取得します
	//セッションに記憶します

	       $RndoderID= mt_rand(0, 65536);
	       $RndoderID=$RndoderID+100000;
	       //８文字マックスだった $Pass=$Trkymd.$hour.$min.$sec.$RndoderID.'fp';
	       //$reservorder=$RndoderID."-".$min.$Trkymd."-".$sec.$hour;
	       $RndoderID= mt_rand(0, 999);
	       $RndoderID=$RndoderID+1000;
	       $reservorder=$RndoderID."-".$Trkymd."-".$hour.$min.$sec;


		$chkurl=$PCSSL_10."/m.php?sc=dsp_user_em&ck=$userid&xd=$RndoderID&ems=$min$hour$sec&resv=$reservorder";

	       //予約情報を追加します 
	       $user_khn_ID = $userid;
	       $jspot_khn_ID = $hki;
	       $svstype_khn_ID = $svstype;
	       $svstime_khn_ID = $svstime;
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
	            exit;
	       }
	}
	//20180125 End


?>


   
    <!-- HOTEL-LIST -->
    <?php
    while( $row = mysql_fetch_array( $sth_jspotlist) ){
        print'
    <section>
    	<article>
        	<div id="h_title"><h1>' . $row[jspotname] . '</h1><h2>[' . $row[jspotarea] . ']</h2></div>
            <div id="container">
                <div class="clearfix">
                <!-- <div id="h_pict"><img src="img/jspot_img/' . $row[jspotpict] . '" width="100%" alt=""/></div> -->
                <div id="h_pict"><img src="upimg/' . '0000000001' .'/'. $row[jspot_khn_id] .'/' . $row[jspotpict] . '" width="100%" alt=""/></div>
                <div id="h_cmnt">
                	<p>' . $row[jspotcmnt] . '</p>
                </div>\
				</div>
                <div id="h_add">〒' . $row[jspotzip] . ' ' . $row[jspotadr1] . '</div>
                <div id="h_tel">TEL : ' . $row[jspotjtelno] . '</div>
        ';

	if ($emailsts == 10){
		//メールアドレスは確認済みです
		require_once("./phmail/mail_jspotok.php");
		mail_jspotok($useremail,"hname","url",$user_khn_id,$userpass,$useremail,$reservorder,$daystrnowfull,$strtimem,$svstimename,$svstypename,$useremail,$jspotname,$jspotadr,$jspottelno,$now,$svstimekbnname,$svstimeprice,$chkintime,$chkouttime);
		if (strlen($jspotemail)>3){
		//ホテルあてにもメールを飛ばす
			mail_jspotok($jspotemail,"hname","url",$user_khn_id,$userpass,$useremail,$reservorder,$daystrnowfull,$strtimem,$svstimename,$svstypename,$useremail,$jspotname,$jspotadr,$jspottelno,$now,$svstimekbnname,$svstimeprice,$chkintime,$chkouttime);
		}
	}else{
		//メールアドレスを確認します
		require_once("./phmail/mail_jspotemailsts.php");
		mail_jspotemailsts($useremail,"hname",$chkurl,$user_khn_id,$userpass,$useremail,$reservorder,$daystrnowfull,$strtimem,$svstimename,$svstypename,$useremail,$jspotname,$jspotadr,$jspottelno,$now,$svstimekbnname,$svstimeprice,$chkintime,$chkouttime);
		if (strlen($jspotemail)>3){
		//ホテルあてにもメールを飛ばす
			mail_jspotemailsts($jspotemail,"hname",$chkurl,$user_khn_id,$userpass,$useremail,$reservorder,$daystrnowfull,$strtimem,$svstimename,$svstypename,$useremail,$jspotname,$jspotadr,$jspottelno,$now,$svstimekbnname,$svstimeprice,$chkintime,$chkouttime);
		}
	}

    ?>


        <form role="form" action="m.php" method=POST name=Form>
        <input type="hidden" name=AC value="" >
        <input type="hidden" name=SC value="dsp_top" >

        <input type="hidden" name=hki value="<?PHP echo $hki ?>" >
        <input type="hidden" name=yymd value="<?PHP echo $yymd ?>" >
        <input type="hidden" name=svstype value="<?PHP echo $row[svstype_khn_id] ?>" >
        <input type="hidden" name=svstime value="<?PHP echo $row[svstime_khn_id] ?>" >
        <input type="hidden" name=strtime value="<?PHP echo $strtime ?>" >
        <input type="hidden" name=email value="<?PHP echo $email ?>" >
        <input type="hidden" name=userid value="<?PHP echo $userid ?>" >
        <input type="hidden" name=userpass value="<?PHP echo $userpass ?>" >
        <input type="hidden" name=reservorder value="<?PHP echo $reservorder ?>" >

        <?php
             //$svskey = $hki."_".$row[svstype_khn_id];
             //$svstype = $row[svstype_khn_id];
             //echo $hki."_".$row[svstype_khn_id];
             //echo "aki:".$svstype_akim["$hki_$svstype"]."<br>";
             //echo "res".$svstype_reserv["$hki_$svstype"]."<br>" ;
             //echo "su".$svstype_suryo["$hki_$svstype"]."<br>" ;
             //echo "na".$svstype_name["$hki_$svstype"]."<br>" ;

	//20180125 Start
	if ($yoyakuflg == 1 ){

            print'
        <section>
        	<article>
            <div id="container">
                <h3>選択プラン:<b>' . $svstimekbnname . '</b></h3>
                <h3>選択メニュー:<b>' . $svstypename . '</b></h3>
                <h3>選択サービス:<b>' . $svstimename . '</b></h3><h5><b>' . $svsdtl . '</b>:'.$svstimeprice.' 円</h5>
                <h3>ご来店予約日:<b>' . $daystrnowfull . '</b></h3>
                <h3>チェックイン時刻:<b>' . $strtimem . '</b></h3>
            ';

		print '<br>';
		print '            <h3>'.$submittag.'</h3>';
		print '<br>';
		print '<br>';
		print '            <h3>恐れ入りますが、プランのお選びなおしをお願いいたします。</h3>';
		print '<br>';


	}else{

	if ($emailsts == 10){
	}else{
		print '<br>';
		print '            <div style="border:2px solid #f00; padding:3px;  margin:5px auto"><p align="center;">お客様のメールアドレスは未確認のため予約は<span style="color:red">未確定状態</span>です。<br>';
		print '            <p align="center">届きましたメールのURLをクリックして予約の確定を行ってください。<br>';
		print '            <p style="color:red" align="center">※予約の確定を行わないまま、所定のお時間を過ぎますと、<br>自動キャンセルとなります。</p></div>';
		print '<br>';
	}


            print'
        <section>
        	<article>
            <div id="container">
                <div style=" background-color:#333; padding:3px;  margin:5px auto">
					<p align="center" style="color:#fff;">あなたのIDは、</p>
					<p align="center" style="color:#fff;">'.$reservorder .'</p>
				</div>
					<p align="center">ご来店時に上記IDをご提示ください。<br>
					なお、IDはメールにもお送りしております。<br>
					ご来店を心よりお待ちしております。</p>
				<div style="width:80%; margin:5px auto; padding:3px;">
					<p><b>' . $svsdtl . '</b></p>
					<p align="right">'.$svstimeprice.' 円</p>
					<p>選択プラン:<b>' . $svstimekbnname . '</b></p>
					<p>選択メニュー:<b>' . $svstypename . '</b></p>
					<p>選択サービス:<b>' . $svstimename . '</b></p>
					<p>ご来店予約日:<b>' . $daystrnowfull . '</b></p>
					<p>チェックイン時刻:<b>' . $strtimem . '</b></p>
					<p>認証メールアドレス:<b>' . $email . '</b></p>
				</div>
            ';
		print '<br>';
	}
	//20180125 End

         ?>



     <!--       <button type="button" class="btn btn-info" onClick=doIt('dsp_user_jspotregok','AINS') ><i class="fa fa-save fa-lg"></i><?php echo $daystrnowfull ?> 予約する</button> -->


        </form>

    <?php    
        print'

            </div>
        </article>
    </section>'
    ;
    }
    ?>
    <!-- TYPE-LIST -->




<!--                <div id="h_yoyaku"><a href="m.php?sc=dsp_user_jspotdtl&hki=' . $row[jspot_khn_id]  . '&yymd=' . $yymd . '"  target="_blank">(' . $daystrnowfull . ')で予約する</a></div>
-->

</p>



</div><!--container_end-->

    <script src="js/scripts-futta.js"></script>

<?php

require("$PCMOJPATH/phdsp/dsp_futta.php");
?>
