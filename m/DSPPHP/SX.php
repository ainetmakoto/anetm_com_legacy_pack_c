<?php



	//暗号化部分を数字にします。
	$PistrANGOTONUM=$NetID;
	$PistrANGOTONUM=COV_ANGOTONUM($PistrANGOTONUM);
	$ANetID=$PistrANGOTONUM;



	$MseqID=$ANetID;

	$WWAMseqID=$MseqID;
	$WWAMcmmembID=$McmmembID;




#	if ( $McmmembID =~ /[^0-9]/ ) {
	if ( strlen($McmmembID) == 10 ) {
	}else{
		//半角英数字でないとき

		if (strlen($McmmembID) == 0){
		}else{


			$PistrANGOTONUM=$McmmembID;
			$PistrANGOTONUM=COV_ANGOTONUM($PistrANGOTONUM);
			$AMcmmembID=$PistrANGOTONUM;


			//さらに、めるCOMメンバーIDの先頭に、０ずめして８桁にします。
			$McmmembID=$AMcmmembID;
			$McmmembID = substr($McmmembID + 10000000000,1,10);

		}

	}




#	if ( $OyamembID =~ /[^0-9]/ ) {
	if ( strlen($OyamembID) == 10 ) {
	}else{
		//半角英数字でないとき

		if (strlen($OyamembID) == 0){
		}else{


			$PistrANGOTONUM=$OyamembID;
			$PistrANGOTONUM=COV_ANGOTONUM($PistrANGOTONUM);
			$AOyamembID=$PistrANGOTONUM;


			//さらに、めるCOMメンバーIDの先頭に、０ずめして１０桁にします。
			$OyamembID=$AOyamembID;
			$OyamembID = substr($OyamembID + 10000000000,1,10);

		}

	}











//存在しないメールマガジンの場合は、無効にします。
	$spderr=0;
	$PistrMEMBID=$McmmembID;
	$PistrMSEQID=$MseqID;
	//SQL_CHK_YT2010_MEMBIDMSEQID();
//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_YT2010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".MGZID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".MELMAGID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".KATID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".HKSYS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".MELMAGNAM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".MELMAGS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".MELMAGURL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".BACKNOURL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".HKBSU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".HKSYUKIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".HKMON ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".HKTUE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".HKWEB ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".HKTHU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".HKFRI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".HKSAT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".HKSUN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".SGKOU ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".MELMAG51 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".MELMAG52 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".MELMAG53 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".MELMAG54 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".MELMAG55 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".BAIKBN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT2010.".EMAIL ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_YT2010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_YT2010.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_YT2010.".MSEQID = ".$PistrMSEQID."";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_YT2010.".DATAFLG <>30";




	$result = mysql_query($ls_sql1);
	//件数の獲得
	$reccount = mysql_num_rows($result);


$intRet = $reccount;

	if ($intRet == 0){

		//ＨＰ版の場合は、その番号が適切であるかどうかを確認します。
		//ＨＰ版の場合は、ＷＷＳページ作成時に先に作られておく必要があります
		//このため、テーブルのチェックを行います
		$PistrMEMBID=$McmmembID;
		$PistrMSEQID=$MseqID;
		//SQL_CHK_MZ6192_MEMBIDMSEQID();
//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_MZ6192.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".DSPSTCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".DSPSMCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".DSPDF1CNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".DSPDF2CNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".DSPDF3CNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".DSPDF4CNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".GYOMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".SYOZAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_MZ6192;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_MZ6192.".DATAFLG <>30";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_MZ6192.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_MZ6192.".MSEQID = '".$PistrMSEQID."'";



	$result = mysql_query($ls_sql1);
	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

		if ($intRet == 0){

			$spderr=1;
		}else{
			//20030201より、以降にログインした人でなければ、スピードくじは使えません
			$PistrMEMBID=$McmmembID;
			//SQL_CHK_YT6010_MEMBID();
//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_YT6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".ADRHO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".MONNUMGEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".MONNUMOLD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".STSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".ATAFF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".OYAMEMBID1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".OYAMEMBID2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".OYAMEMBIDWEB ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_YT6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_YT6010.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_YT6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_YT6010.".MEMBSTS ='10'";


	$result = mysql_query($ls_sql1);
	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

			if ($intRet == 0){

				$spderr=1;
			}else{

				//$ref = $sth->fetchrow_hashref();

		        	//$Linymd = $ref->{'LINYMD'};

				$ref = mysql_fetch_array($result);

		        	$Linymd = $ref["LINYMD"];

				if ($Linymd > '20030201'){
				}else{
				
						
					$spderr=1;
				}
			}

		}

	}else{
	//20030201より、以降にログインした人でなければ、スピードくじは使えません
		$PistrMEMBID=$McmmembID;
		//SQL_CHK_YT6010_MEMBID();
//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_YT6010.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".EMAIL ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".HNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".PASS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".CMPNAME ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".CMPNAMEF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".SIMEI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".SIMEIF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".YBNNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".ADRKENID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".ADRSI ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".ADRHO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".JTELNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".FAXNO ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".GP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".VP ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".MONNUMGEN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".MONNUMOLD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".STSID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".OYAMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".SYID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".IMODE ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".ATAFF ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".LOGIN ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".LINYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".LINTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".MEMBSTS ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".NKYYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".NKYTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".DATAFLG ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".TRKTIM ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".OYAMEMBID1 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".OYAMEMBID2 ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_YT6010.".OYAMEMBIDWEB ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_YT6010;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_YT6010.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_YT6010.".DATAFLG <>'30'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_YT6010.".MEMBSTS ='10'";


	$result = mysql_query($ls_sql1);
	//件数の獲得
	$reccount = mysql_num_rows($result);

$intRet = $reccount;

		if ($intRet == 0){

			$spderr=1;
		}else{

			//$ref = $sth->fetchrow_hashref();
			
			$ref = mysql_fetch_array($result);

	        	$Linymd = $ref["LINYMD"];
			if ($Linymd > '20030201'){
			}else{
		
				
				$spderr=1;
			}
		}
	}





	if ($spderr == 1){

		$Urlnam = 'http://warashi.com/y/?ngc';
		#echo "Location: $Urlnam\n\n";

		echo "Content-type: text/html\n\n";
		echo "<HTML>\n";
		echo "<HEAD>\n";
		echo "<TITLE>わらしべネット</TITLE>\n";
		echo "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
		#echo "<meta http-equiv=\"refresh\" content=\"10\";URL=$Urlnam>\n";
		echo "	<SCRIPT language=JavaScript>\n";
		echo " <!--\n";
		echo "		document.location.href = '$Urlnam';\n";
		echo "	//-->\n";
		echo "	</SCRIPT>\n";
		echo "</HEAD>\n";
		echo "<body >\n";
		#echo "<a href=\"$Urlnam\">１０秒たっても 表\示されない場合、ここをクリックして下さい。</a><br>\n";

		echo "</body>\n";
		echo "</HTML>\n";
		exit;
	}





	$PistrMEMBID=$McmmembID;
	$PistrMSEQID=$MseqID;
	//SQL_CHK_MZ6192_MEMBIDMSEQID();
//初期化
$intRet = 1;

	$ls_sql1 = " select ";
	$ls_sql1 = $ls_sql1.$PCTABLE_MZ6192.".MEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".MSEQID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".DSPSTCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".DSPSMCNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".DSPDF1CNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".DSPDF2CNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".DSPDF3CNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".DSPDF4CNT ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".GYOMEMBID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".SYOZAIID ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".TRKYMD ";
	$ls_sql1 = $ls_sql1.",".$PCTABLE_MZ6192.".TRKTIM ";
	$ls_sql1 = $ls_sql1." from ".$PCTABLE_MZ6192;
	$ls_sql1 = $ls_sql1." where ".$PCTABLE_MZ6192.".DATAFLG <>30";

	$ls_sql1 = $ls_sql1." and ".$PCTABLE_MZ6192.".MEMBID = '".$PistrMEMBID."'";
	$ls_sql1 = $ls_sql1." and ".$PCTABLE_MZ6192.".MSEQID = '".$PistrMSEQID."'";



	$result = mysql_query($ls_sql1);
	//件数の獲得
	$reccount = mysql_num_rows($result);
$intRet = $reccount;

	if ($intRet == 0){
		$Dspcnt=1;
		$Dspstcnt=1;
		$Dspsmcnt=0;
		$MZTAIHIMembID=$MembID;
		$MembID=$McmmembID;
		//SQL_INS_MZ6192_MEMBIDMSEQID();
//初期化
$intRet = 1;


	$query = " insert into ".$PCTABLE_MZ6192."(";
	$query = $query."MEMBID";
	$query = $query.",MSEQID";
	$query = $query.",DSPSTCNT";
	$query = $query.",DSPSMCNT";
	$query = $query.",DATAFLG";
	$query = $query.",TRKYMD";
	$query = $query.",TRKTIM)";
	$query = $query." VALUES (";
	$query = $query."'".$MembID."'";
	$query = $query.",'".$MseqID."'";
	$query = $query.",'".$Dspstcnt."'";
	$query = $query.",'".$Dspsmcnt."'";
	$query = $query.","."10"."";
	$query = $query.",'".$Trkymd."'";
	$query = $query.",'".$Trktim."'";
	$query = $query.")";



	$result = mysql_query($query);
$intRet = 0;



		$MembID=$MZTAIHIMembID;
	}else{

		$Dspcnt=1;
		$Dspstcnt=1;
		$Dspsmcnt=0;
		$MZTAIHIMembID=$MembID;
		$PistrMEMBID=$McmmembID;
		$PistrMSEQID=$MseqID;
		//SQL_UPD_MZ6192_MEMBIDMSEQIDADDDSPSTCNT();
//初期化
$intRet = 1;

	$query = " update ".$PCTABLE_MZ6192." set ";
	$query = $query."DSPSTCNT = DSPSTCNT + '".$Dspstcnt."'";
	$query = $query.",DATAFLG = "."10"."";
	$query = $query.",TRKYMD = '".$Trkymd."'";
	$query = $query.",TRKTIM = '".$Trktim."'";
	$query = $query." where ".$PCTABLE_MZ6192.".DATAFLG <>30";
	$query = $query." and ".$PCTABLE_MZ6192.".MEMBID = '".$PistrMEMBID."'";
	$query = $query." and ".$PCTABLE_MZ6192.".MSEQID = '".$PistrMSEQID."'";



	$result = mysql_query($query);
$intRet = 0;

		$MembID=$MZTAIHIMembID;

	}











	if (strlen($GyomembID) == 0){
		$GyomembID=$in{'g'};
	}
	if (strlen($SyozaiID) == 0){
		$SyozaiID=$in{'s'};
	}



##スピードくじ抽選もしくは、自分のランキング確認画面表示

$StrQuery = '';
$StrQuery = $ENV{'QUERY_STRING'};


?>




<HTML>
<HEAD>
<TITLE>わらしべネット</TITLE>
<meta http-equiv="Content-Type" content="text/html; charset=Shift_JIS">
<body bgcolor="#FFFFFF">

<center>しばらくお待ちください・・・・・・</center>

<SCRIPT language=JavaScript>
<!--
function doSaveCookie(strobjName,obj)
{
   objName = strobjName;
   objDay = 7;

   objPATHName = "/j/";
   objDOMAINName = "requestem.com";

   setDay = new Date();
   setDay.setTime(setDay.getTime()+(objDay*1000*60*60*24));
   strDay = setDay.toGMTString();

 
   document.cookie = objName + "=" + escape(obj) + ";expires=" + strDay + ";path=" + objPATHName + ";domain=" + objDOMAINName + ";";


}

<?php

echo "doSaveCookie('ud','$StrQuery');\n";
echo "doSaveCookie('gy','$GyomembID');\n";
echo "doSaveCookie('oy','$McmmembID');\n";
echo "doSaveCookie('nn','$MseqID');\n";
echo "doSaveCookie('sy','$SyozaiID');\n";
echo "doSaveCookie('cn','0');\n";
echo "doSaveCookie('ki','$sec$hour$mon$min$mday$year$Ipnam');\n";
echo "doSaveCookie('pr','0');\n";



?>


	setTimeout("doDSPPAGE()", 3000);

function doDSPPAGE()
{
document.location.href = 'http://requestem.com/j/js.htm';
}

//-->
</script>


</body>


</HTML>

