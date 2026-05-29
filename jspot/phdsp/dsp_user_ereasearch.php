<?php

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1010.php"); //HTL_HOTEL_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1020.php"); //HTL_RESERV_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1030.php"); //HTL_SVSTIME_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1040.php"); //HTL_SVSTYPE_KHN
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLJSP1050.php"); //HTL_USER_KHN

//$Yoyakuymd = $yymd;

//$Hotel_khn_ID = $hki;


if (strlen($yymd)>0 ){
}else{
    $yymd= date("Ymd", strtotime("+0 day"  ));
}

$daystrparam=$yymd;
$daystrnowfull= date("Y/m/d", strtotime("$yymd"  ));

require("$PCMOJPATH/phdsp/chk_jspotlist.php");
require("$PCMOJPATH/phdsp/chk_jspotdtl.php");

$calref = 'sc=dsp_user_jspotdtl';

require("$PCMOJPATH/phdsp/dsp_head.php");

	//ここで、ホテル  のサービス IDをチェックする
	//$PistrSVSTIME_KHN_ID=$Svstime_khn_ID;
	//SQL_CHK_HTL1030_SVSTIME_KHN_ID($PiobjRDB_Database);
	$PistrKENSAK = "sts = '10' ";
	$PistrKENSAK .= "and jspot_khn_id = '".$hki."'";
	SQL_CHK_HTL1030_ALLKENSAK($PiobjRDB_Database);
	$sthtime = $sth;
        $svstime_option ='';
        while( $row = mysql_fetch_array( $sthtime) ){
            $svstime_option .= '<option value="' . $row[svstime_khn_id] . '">' . $row[svstimename] . '</option>';
        }


	//ここで、ホテル  のサービス IDをチェックする
	//$PistrSVSTIME_KHN_ID=$Svstime_khn_ID;
	//SQL_CHK_HTL1030_SVSTIME_KHN_ID($PiobjRDB_Database);
	$PistrKENSAK = "sts = '10' ";
	$PistrKENSAK .= "and jspot_khn_id = '".$hki."'";
	SQL_CHK_HTL1040_ALLKENSAK($PiobjRDB_Database);
	$sthtype = $sth;



//メールアドレスがない場合は、新規に追加へ誘導します 


//ユーザーIDを記憶取得します
//セッションに記憶します



?>

        <form role="form" action="m.php" method=POST name=Form>
        <input type="hidden" name=AC value="" >
        <input type="hidden" name=SC value="dsp_user_ereasearchselect" >

        <input type="hidden" name=hki value="<?PHP echo $hki ?>" >
        <input type="hidden" name=yymd value="<?PHP echo $yymd ?>" >
        <input type="hidden" name=svstype value="<?PHP echo $svstype ?>" >
        <input type="hidden" name=svstime value="<?PHP echo $svstime ?>" >

    <!-- HOTEL-LIST -->
    <section>
    	<article>

            <div id="container">
                
                <div id="h_add"><font color=#FF0000><h1><b>エリア検索</b></h1></div>
                <div id="h_add">都道府県名を選択してください</div>
                <div id="h_tel"></div>


                <!--/nav-->
                <div class="ereamenu">
                <ul>
                   <li>
                    <a class="list">北海道</a>
                       <ul class="submenu">
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','北海道 ＞＞北海道,北海道');" >北海道 </a></li>
                       </ul>
                   </li>
                   <li>
                    <a class="list">東北</a>
                       <ul class="submenu">
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','東北 ＞＞青森県,青森県');" >青森県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','東北 ＞＞岩手県,岩手県');" >岩手県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','東北 ＞＞秋田県,秋田県');" >秋田県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','東北 ＞＞宮城県,宮城県');" >宮城県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','東北 ＞＞山形県,山形県');" >山形県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','東北 ＞＞福島県,福島県');" >福島県 </a></li>
                        </ul>
                    </li>

                    <li>
                    <a class="list">関東</a>
                       <ul class="submenu">
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','関東 ＞＞茨城県,茨城県');" >茨城県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','関東 ＞＞栃木県,栃木県');" >栃木県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','関東 ＞＞群馬県,群馬県');" >群馬県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','関東 ＞＞埼玉県,埼玉県');" >埼玉県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','関東 ＞＞千葉県,千葉県');" >千葉県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','関東 ＞＞東京都,東京都');" >東京都   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','関東 ＞＞神奈川県,神奈川県');" >神奈川県 </a></li>
                        </ul>
                    </li>

                    <li>
                    <a class="list">中部</a>
                       <ul class="submenu">
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','中部 ＞＞山梨県,山梨県');" >山梨県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','中部 ＞＞長野県,長野県');" >長野県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','中部 ＞＞新潟県,新潟県');" >新潟県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','中部 ＞＞富山県,富山県');" >富山県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','中部 ＞＞石川県,石川県');" >石川県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','中部 ＞＞福井県,福井県');" >福井県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','中部 ＞＞静岡県,静岡県');" >静岡県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','中部 ＞＞岐阜県,岐阜県');" >岐阜県 </a></li>
                        </ul>
                    </li>

                    <li>
                    <a class="list">近畿</a>
                       <ul class="submenu">
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','近畿 ＞＞三重県,三重県');" >三重県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','近畿 ＞＞滋賀県,滋賀県');" >滋賀県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','近畿 ＞＞京都府,京都府');" >京都府   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','近畿 ＞＞大阪府,大阪府');" >大阪府   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','近畿 ＞＞兵庫県,兵庫県');" >兵庫県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','近畿 ＞＞奈良県,奈良県');" >奈良県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','近畿 ＞＞和歌山県,和歌山県');" >和歌山県 </a></li>
                        </ul>
                    </li>

                    <li>
                    <a class="list">中国</a>
                       <ul class="submenu">
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','中国 ＞＞鳥取県,鳥取県');" >鳥取県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','中国 ＞＞島根県,島根県');" >島根県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','中国 ＞＞岡山県,岡山県');" >岡山県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','中国 ＞＞広島県,広島県');" >広島県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','中国 ＞＞山口県,山口県');" >山口県 </a></li>
                        </ul>
                    </li>

                    <li>
                    <a class="list">四国</a>
                       <ul class="submenu">
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','四国 ＞＞香川県,香川県');" >香川県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','四国 ＞＞愛媛県,愛媛県');" >愛媛県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','四国 ＞＞徳島県,徳島県');" >徳島県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','四国 ＞＞高知県,高知県');" >高知県 </a></li>
                        </ul>
                    </li>

                    <li>
                    <a class="list">九州・沖縄</a>
                       <ul class="submenu">
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','九州・沖縄 ＞＞福岡県,福岡県');" >福岡県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','九州・沖縄 ＞＞佐賀県,佐賀県');" >佐賀県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','九州・沖縄 ＞＞長崎県,長崎県');" >長崎県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','九州・沖縄 ＞＞熊本県,熊本県');" >熊本県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','九州・沖縄 ＞＞大分県,大分県');" >大分県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','九州・沖縄 ＞＞宮崎県,宮崎県');" >宮崎県   </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','九州・沖縄 ＞＞鹿児島県,鹿児島県');" >鹿児島県 </a></li>
                        <li><a class="sublist" ="#" onclick="doIt('dsp_user_ereasearchselect','九州・沖縄 ＞＞沖縄県,沖縄県');" >沖縄県   </a></li>
                        </ul>
                    </li>

                </ul>
                </div>
                <!--/nav-->


            </div>
        </article>
    </section>


        </form>


</p>


    <script>
// ACCORDION
$(function() {
    function accordion() {
        $(this).toggleClass("active").next().slideToggle(500);
    }
    $(".ereamenu .list").click(accordion);
});
    </script>


</div><!--container_end-->
<?PHP require_once "phdsp/dsp_forml.php";?>

    <script src="js/scripts-futta.js"></script>
    
<!--    <script src="js/accordion.js"></script> -->



<?php

require("$PCMOJPATH/phdsp/dsp_futta.php");
?>
