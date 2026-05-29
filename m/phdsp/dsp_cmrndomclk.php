<?php
//sc=chk_quizdata
//クイズデータを取得する


require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6662.php");



	##VCON系
	$ClkmgzID=10;

	##ヘッダ部
	$Vmail = '';

	$PistrCLKMGZID=$ClkmgzID;
	$PistrMGZSEQ=1;
	$PistrSTRYMD=$Trkymd;
	$PistrENDYMD=$Trkymd;
	SQL_CHK_ANM6662_CLKMGZIDMGZSEQSTRYMDENDYMD($PiobjRDB_Database);
	$Kair=0;
	while($ref = mysql_fetch_array($sth)) {

		$Kair++;
		if ($Kair == 1){
		}else{
			$Vmail .= "\n";
		}

	       	$Melmagx = $ref['MELMAGX'];
		$Vmail .= "$Melmagx";

	}


	$Melmagx1=$Vmail;


	##記事中部
	$Vmail = '';

	$PistrCLKMGZID=$ClkmgzID;
	$PistrMGZSEQ=2;
	$PistrSTRYMD=$Trkymd;
	$PistrENDYMD=$Trkymd;
	SQL_CHK_ANM6662_CLKMGZIDMGZSEQSTRYMDENDYMD($PiobjRDB_Database);
	$Kair=0;
	while($ref = mysql_fetch_array($sth)) {

		$Kair++;
		if ($Kair == 1){
		}else{
			$Vmail .= "\n";
		}

	       	$Melmagx = $ref['MELMAGX'];
		$Vmail .= "$Melmagx";

	}


	$Melmagx2=$Vmail;


	##フッタ部
	$Vmail = '';

	$PistrCLKMGZID=$ClkmgzID;
	$PistrMGZSEQ=3;
	$PistrSTRYMD=$Trkymd;
	$PistrENDYMD=$Trkymd;
	SQL_CHK_ANM6662_CLKMGZIDMGZSEQSTRYMDENDYMD($PiobjRDB_Database);
	//SQL_CHK_6662_CLKMGZIDMGZSEQ();
	$Kair=0;
	while($ref = mysql_fetch_array($sth)) {

		$Kair++;
		if ($Kair == 1){
		}else{
			$Vmail .= "\n";
		}

	       	$Melmagx = $ref['MELMAGX'];
		$Vmail .= "$Melmagx";

	}


	$Melmagx3=$Vmail;


?>
