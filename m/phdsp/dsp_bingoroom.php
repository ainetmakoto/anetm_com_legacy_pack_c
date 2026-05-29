<?php
//sc=dsp_bingoroom
//ビンゴ設定画面を表示

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3410.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3440.php");

//ツクル君
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM3430.php");

$htmldatas = '';


/////////////

require_once("./phdsp/chk_secure.php");

require_once("./phdsp/chk_bingodata.php");


$htmlbody .= $Hname."様<br />\n";





	$htmlbody .= $KONTable."<br>\n";


$KONTable .= "<font size=\"2\" color=\"#0000FF\"><b>× $KONKAIFidkitaigp GP</b></font><br><br>\n";



	$htmlbody .= "<SCRIPT language=JavaScript>\n";
	$htmlbody .= "<!--\n";

$htmlbody .= "//画像を配列に格納する\n";
$htmlbody .= "var img = new Array();\n";
$htmlbody .= "\n";
$htmlbody .= "img[0] = new Image();\n";
$htmlbody .= "img[0].src = \"smfimage/smfbingo_no_tache_1.png\";\n";
$htmlbody .= "img[1] = new Image();\n";
$htmlbody .= "img[1].src = \"smfimage/smfbingo_no_01_1.png\";\n";
$htmlbody .= "img[2] = new Image();\n";
$htmlbody .= "img[2].src = \"smfimage/smfbingo_no_02_1.png\";\n";
$htmlbody .= "img[3] = new Image();\n";
$htmlbody .= "img[3].src = \"smfimage/smfbingo_no_03_1.png\";\n";
$htmlbody .= "img[4] = new Image();\n";
$htmlbody .= "img[4].src = \"smfimage/smfbingo_no_04_1.png\";\n";
$htmlbody .= "img[5] = new Image();\n";
$htmlbody .= "img[5].src = \"smfimage/smfbingo_no_05_1.png\";\n";
$htmlbody .= "img[6] = new Image();\n";
$htmlbody .= "img[6].src = \"smfimage/smfbingo_no_06_1.png\";\n";
$htmlbody .= "img[7] = new Image();\n";
$htmlbody .= "img[7].src = \"smfimage/smfbingo_no_07_1.png\";\n";
$htmlbody .= "img[8] = new Image();\n";
$htmlbody .= "img[8].src = \"smfimage/smfbingo_no_08_1.png\";\n";
$htmlbody .= "img[9] = new Image();\n";
$htmlbody .= "img[9].src = \"smfimage/smfbingo_no_09_1.png\";\n";
$htmlbody .= "img[10] = new Image();\n";
$htmlbody .= "img[10].src = \"smfimage/smfbingo_no_10_1.png\";\n";
$htmlbody .= "\n";
$htmlbody .= "img[11] = new Image();\n";
$htmlbody .= "img[11].src = \"smfimage/smfbingo_no_11_1.png\";\n";
$htmlbody .= "img[12] = new Image();\n";
$htmlbody .= "img[12].src = \"smfimage/smfbingo_no_12_1.png\";\n";
$htmlbody .= "img[13] = new Image();\n";
$htmlbody .= "img[13].src = \"smfimage/smfbingo_no_13_1.png\";\n";
$htmlbody .= "img[14] = new Image();\n";
$htmlbody .= "img[14].src = \"smfimage/smfbingo_no_14_1.png\";\n";
$htmlbody .= "img[15] = new Image();\n";
$htmlbody .= "img[15].src = \"smfimage/smfbingo_no_15_1.png\";\n";
$htmlbody .= "img[16] = new Image();\n";
$htmlbody .= "img[16].src = \"smfimage/smfbingo_no_16_1.png\";\n";
$htmlbody .= "img[17] = new Image();\n";
$htmlbody .= "img[17].src = \"smfimage/smfbingo_no_17_1.png\";\n";
$htmlbody .= "img[18] = new Image();\n";
$htmlbody .= "img[18].src = \"smfimage/smfbingo_no_18_1.png\";\n";
$htmlbody .= "img[19] = new Image();\n";
$htmlbody .= "img[19].src = \"smfimage/smfbingo_no_19_1.png\";\n";
$htmlbody .= "img[20] = new Image();\n";
$htmlbody .= "img[20].src = \"smfimage/smfbingo_no_20_1.png\";\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "img[21] = new Image();\n";
$htmlbody .= "img[21].src = \"smfimage/smfbingo_no_21_1.png\";\n";
$htmlbody .= "img[22] = new Image();\n";
$htmlbody .= "img[22].src = \"smfimage/smfbingo_no_22_1.png\";\n";
$htmlbody .= "img[23] = new Image();\n";
$htmlbody .= "img[23].src = \"smfimage/smfbingo_no_23_1.png\";\n";
$htmlbody .= "img[24] = new Image();\n";
$htmlbody .= "img[24].src = \"smfimage/smfbingo_no_24_1.png\";\n";
$htmlbody .= "img[25] = new Image();\n";
$htmlbody .= "img[25].src = \"smfimage/smfbingo_no_25_1.png\";\n";
$htmlbody .= "img[26] = new Image();\n";
$htmlbody .= "img[26].src = \"smfimage/smfbingo_no_bingo_1.png\";\n";
$htmlbody .= "img[27] = new Image();\n";
$htmlbody .= "img[27].src = \"smfimage/smfbingo_no_open_1.png\";\n";
$htmlbody .= "img[28] = new Image();\n";
$htmlbody .= "img[28].src = \"smfimage/smfbingo_no_reach_1.png\";\n";
$htmlbody .= "img[29] = new Image();\n";
$htmlbody .= "img[29].src = \"smfimage/smfbingo_no_sp_1.png\";\n";
$htmlbody .= "img[30] = new Image();\n";
$htmlbody .= "img[30].src = \"smfimage/smfbingo_no_10_1.png\";\n";
$htmlbody .= "\n";



	$htmlbody .= "function SetBingoNum(bobj){\n";
	$htmlbody .= "var a=parseInt(document.Form1.BAXX.value);\n";
	#$htmlbody .= "	if (a == 0){\n";
	#$htmlbody .= "   a=document.Form1.BAXX.value;\n";
	#$htmlbody .= "   a = document.Form1.BAXX.value;\n";
	#$htmlbody .= "	}\n";
	$htmlbody .= "	if (document.Form1.elements[\"b\"+bobj].value == \"--\"){\n";
	$htmlbody .= "		a = a + 1;\n";
	$htmlbody .= "		b = 100 + a;\n";
	$htmlbody .= "		theSTRB = new String(b);\n";
	$htmlbody .= "		b = theSTRB.substr(1,2);\n";

	$htmlbody .= "		document.Form1.elements[\"b\"+bobj].value = b;\n";

	#$htmlbody .= "		document.Form1.elements[\"b\"+bobj+\"i\"].src = \"images/b\" + b + \".gif\"; \n";


$htmlbody .= "		//画像を切り替える\n";
$htmlbody .= "		//document.getElementById(\"gazo\").src=img[cnt].src;\n";
$htmlbody .= "		//document.Form1.elements[\"bimg\"+bobj].src=img[(b*1)].src;\n";
$htmlbody .= "		document.getElementById(\"bimg\"+bobj).src=img[(b*1)].src;\n";



	$htmlbody .= "		c = a + 1;\n";
	$htmlbody .= "		b = 100 + c;\n";
	$htmlbody .= "		theSTRB = new String(b);\n";
	$htmlbody .= "		b = theSTRB.substr(1,2);\n";
	$htmlbody .= "	if (a < 25){\n";
	$htmlbody .= "		document.Form1.bxx.value = \"次の番号 \"+ b + \" を設定してください。\";\n";
	$htmlbody .= "	}else{\n";
//	$htmlbody .= "		document.Form1.bxx.value = \"設定が完了しました。「参加する」ボタンを押してください。\";\n";
//	$htmlbody .= "		document.Form1.bxx.value = \"設定が完了。「これで決定！」ボタンを押してください。\";\n";

	$htmlbody .= "		document.Form1.bxx.value = \"設定が完了しました。あなたのかけるＧＰを入力して「これで決定！」ボタンを押してください。\";\n";

	$htmlbody .= "	}\n";
	$htmlbody .= "	}\n";
	$htmlbody .= "document.Form1.BAXX.value=a;\n";
	$htmlbody .= "}\n";
	$htmlbody .= "function SetBingoNums(){\n";
	$htmlbody .= "var a=parseInt(document.Form1.BAXX.value);\n";
	$htmlbody .= "	if (a < 25){\n";
	$htmlbody .= "	        if (a < 1){\n";
	$htmlbody .= "		   a = 0;\n";
	$htmlbody .= "	        }\n";
	$htmlbody .= "		b = 100 + a + 1;\n";
	$htmlbody .= "		theSTRB = new String(b);\n";
	$htmlbody .= "		b = theSTRB.substr(1,2);\n";
	$htmlbody .= "		alert(\"次の番号 \"+ b + \" を設定してください。\");\n";
	$htmlbody .= "		document.Form1.bxx.value = \"次の番号 \"+ b + \" を設定してください。\";\n";
	$htmlbody .= "	}else{\n";
	$htmlbody .= "	        document.Form1.submit();\n";
	$htmlbody .= "	}\n";
	$htmlbody .= "}\n";
	$htmlbody .= "function doIt(stcall,act)\n";
	$htmlbody .= "{\n";
	#$htmlbody .= "	document.Form1.AC.value = act;\n";
	#$htmlbody .= "	document.Form1.SC.value = stcall;\n";
	$htmlbody .= "	document.Form1.FIDKITAIGP.value = 0;\n";
	$htmlbody .= "	document.Form1.submit();\n";
	$htmlbody .= "}\n";

	$htmlbody .= "function SetBingoNumsCls(){\n";
	#$htmlbody .= "var bingonum = new Array(25);\n";
	#$htmlbody .= "var bingonumget = new Array(25);\n";
	#$htmlbody .= "var a=0;\n";

//20140122
	$htmlbody .= "document.Form1.BAXX.value=0;\n";
//20140122

	$htmlbody .= " for (i=1;i<26;i++){\n";

	$htmlbody .= "		bo = 100 + i ;\n";
	$htmlbody .= "		theSTRB = new String(bo);\n";
	$htmlbody .= "		bo = theSTRB.substr(1,2);\n";
	$htmlbody .= "		document.Form1.elements[\"b\"+bo].value = \"--\";\n";

	#$htmlbody .= "		document.Form1.elements[\"b\"+bo+\"i\"].src = \"images/bset.gif\"; \n";


//20140122
$htmlbody .= "		//画像を切り替える\n";
$htmlbody .= "		//document.getElementById(\"gazo\").src=img[cnt].src;\n";
$htmlbody .= "		//document.Form1.elements[\"bimg\"+bobj].src=img[(b*1)].src;\n";
$htmlbody .= "		document.getElementById(\"bimg\"+bo).src=\"smfimage/smfbingo_no_tache_1.png\";\n";
//20140122


	$htmlbody .= "	}\n";

	$htmlbody .= "		document.Form1.bxx.value = \"次の番号 \"+ \"01\" + \" を設定してください。\";\n";

	$htmlbody .= "}\n";




	$htmlbody .= "function SetBingoNumsDef(){\n";
	$htmlbody .= "var bingonum = new Array(25);\n";
	$htmlbody .= "var bingonumget = new Array(25);\n";
	$htmlbody .= "var a=0;\n";
	$htmlbody .= " for (i=1;i<26;i++){\n";
	$htmlbody .= "  bingonum[i]=i;\n";
	$htmlbody .= " }\n";
	$htmlbody .= " for (i=1;i<26;i++){\n";
	$htmlbody .= "  for (ii=1;ii<5000;ii++){\n";
	$htmlbody .= "   myRnd = Math.floor(Math.random()*25); // 0～(myLine-1)の乱数を求める\n";
	$htmlbody .= "   myRnd = myRnd+1;\n";
	$htmlbody .= "   if (bingonum[myRnd]==0){;\n";
	$htmlbody .= "   }else{ \n";
	$htmlbody .= "    bingonumget[i]=bingonum[myRnd];\n";
	$htmlbody .= "    bingonum[myRnd]=0;\n";
	$htmlbody .= "    break;\n";
	$htmlbody .= "   }\n";
	$htmlbody .= "  }\n";
	$htmlbody .= "		a = a + 1;\n";
	$htmlbody .= "		b = 100 + a;\n";
	$htmlbody .= "		theSTRB = new String(b);\n";
	$htmlbody .= "		b = theSTRB.substr(1,2);\n";
	$htmlbody .= "\n";
	$htmlbody .= "\n";
	$htmlbody .= "		bo = 100 + bingonumget[i];\n";
	$htmlbody .= "		theSTRB = new String(bo);\n";
	$htmlbody .= "		bo = theSTRB.substr(1,2);\n";
	$htmlbody .= "\n";
	$htmlbody .= "		document.Form1.elements[\"b\"+bo].value = b;\n";
	#$htmlbody .= "		document.Form1.elements[\"b\"+bo+\"i\"].src = \"images/b\" + b + \".gif\"; \n";


$htmlbody .= "		//画像を切り替える\n";
$htmlbody .= "		//document.getElementById(\"gazo\").src=img[cnt].src;\n";
$htmlbody .= "		//document.Form1.elements[\"bimg\"+bobj].src=img[(b*1)].src;\n";
$htmlbody .= "		document.getElementById(\"bimg\"+bo).src=img[(b*1)].src;\n";


	$htmlbody .= "		c = a + 1;\n";
	$htmlbody .= "		b = 100 + c;\n";
	$htmlbody .= "		theSTRB = new String(b);\n";
	$htmlbody .= "		b = theSTRB.substr(1,2);\n";
	$htmlbody .= "	if (a < 25){\n";
	$htmlbody .= "		document.Form1.bxx.value = \"次の番号 \"+ b + \" を設定してください。\";\n";
	$htmlbody .= "	}else{\n";
//	$htmlbody .= "		document.Form1.bxx.value = \"設定が完了しました。「参加する」ボタンを押してください。\";\n";
//	$htmlbody .= "		document.Form1.bxx.value = \"設定が完了。「これで決定！」ボタンを押してください。\";\n";

	$htmlbody .= "		document.Form1.bxx.value = \"設定が完了しました。あなたのかけるＧＰを入力して「これで決定！」ボタンを押してください。\";\n";

	$htmlbody .= "	}\n";
	$htmlbody .= " }\n";
	$htmlbody .= "document.Form1.BAXX.value=a;\n";
	$htmlbody .= "}\n";



	$htmlbody .= "function MOverB(bobj){\n";
	$htmlbody .= "	if (document.Form1.elements[\"b\"+bobj].value == \"--\"){\n";
	#$htmlbody .= "		document.Form1.elements[\"b\"+bobj+\"i\"].src = \"images/bseta.gif\"; \n";
	$htmlbody .= "	}\n";
	$htmlbody .= "}\n";

	$htmlbody .= "function MOnB(bobj){\n";
	$htmlbody .= "	if (document.Form1.elements[\"b\"+bobj].value == \"--\"){\n";
	#$htmlbody .= "		document.Form1.elements[\"b\"+bobj+\"i\"].src = \"images/bset.gif\"; \n";
	$htmlbody .= "	}\n";
	$htmlbody .= "}\n";

	$htmlbody .= "//-->\n";
	$htmlbody .= "</SCRIPT>\n";










	$htmlbody .= "	<FORM ACTION=$PCPHPNAME_00 METHOD = POST NAME=Form1>\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=AC >\n";
	$htmlbody .= "	<INPUT TYPE=hidden NAME=SC value=\"dsp_bingo\">\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$MembID\"  NAME=\"MEMBID\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkyymd\"  NAME=\"NYMD\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$XNkytim\"  NAME=\"NTIM\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"0\"  NAME=\"BAXX\" >\n";
	$htmlbody .= "<INPUT TYPE=hidden VALUE =\"$sec$hour$mon$min$mday$year$Ipnam\"  NAME=\"z\" >\n";


$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b01\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b02\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b03\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b04\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b05\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b06\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b07\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b08\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b09\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b10\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b11\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b12\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b13\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b14\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b15\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b16\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b17\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b18\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b19\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b20\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b21\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b22\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b23\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b24\" >\n";
$htmlbody .= "<input type=\"hidden\" value=\"--\" name=\"b25\" >\n";


// onClick バージョン
$eventstr='onClick';
//$eventstr='onTouchEnd';

$Fidn01img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg01\" name=\"bimg01\" ".$eventstr."=\"SetBingoNum('01');\">\n";
$Fidn02img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg02\" name=\"bimg02\" ".$eventstr."=\"SetBingoNum('02');\">\n";
$Fidn03img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg03\" name=\"bimg03\" ".$eventstr."=\"SetBingoNum('03');\">\n";
$Fidn04img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg04\" name=\"bimg04\" ".$eventstr."=\"SetBingoNum('04');\">\n";
$Fidn05img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg05\" name=\"bimg05\" ".$eventstr."=\"SetBingoNum('05');\">\n";
$Fidn06img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg06\" name=\"bimg06\" ".$eventstr."=\"SetBingoNum('06');\">\n";
$Fidn07img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg07\" name=\"bimg07\" ".$eventstr."=\"SetBingoNum('07');\">\n";
$Fidn08img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg08\" name=\"bimg08\" ".$eventstr."=\"SetBingoNum('08');\">\n";
$Fidn09img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg09\" name=\"bimg09\" ".$eventstr."=\"SetBingoNum('09');\">\n";
$Fidn10img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg10\" name=\"bimg10\" ".$eventstr."=\"SetBingoNum('10');\">\n";

$Fidn11img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg11\" name=\"bimg11\" ".$eventstr."=\"SetBingoNum('11');\">\n";
$Fidn12img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg12\" name=\"bimg12\" ".$eventstr."=\"SetBingoNum('12');\">\n";
$Fidn13img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg13\" name=\"bimg13\" ".$eventstr."=\"SetBingoNum('13');\">\n";
$Fidn14img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg14\" name=\"bimg14\" ".$eventstr."=\"SetBingoNum('14');\">\n";
$Fidn15img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg15\" name=\"bimg15\" ".$eventstr."=\"SetBingoNum('15');\">\n";
$Fidn16img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg16\" name=\"bimg16\" ".$eventstr."=\"SetBingoNum('16');\">\n";
$Fidn17img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg17\" name=\"bimg17\" ".$eventstr."=\"SetBingoNum('17');\">\n";
$Fidn18img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg18\" name=\"bimg18\" ".$eventstr."=\"SetBingoNum('18');\">\n";
$Fidn19img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg19\" name=\"bimg19\" ".$eventstr."=\"SetBingoNum('19');\">\n";
$Fidn20img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg20\" name=\"bimg20\" ".$eventstr."=\"SetBingoNum('20');\">\n";

$Fidn21img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg21\" name=\"bimg21\" ".$eventstr."=\"SetBingoNum('21');\">\n";
$Fidn22img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg22\" name=\"bimg22\" ".$eventstr."=\"SetBingoNum('22');\">\n";
$Fidn23img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg23\" name=\"bimg23\" ".$eventstr."=\"SetBingoNum('23');\">\n";
$Fidn24img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg24\" name=\"bimg24\" ".$eventstr."=\"SetBingoNum('24');\">\n";
$Fidn25img = "<img src=\"smfimage/smfbingo_no_tache_1.png\" width=\"60\" id=\"bimg25\" name=\"bimg25\" ".$eventstr."=\"SetBingoNum('25');\">\n";


//	$Fidn01img = "<INPUT TYPE=\"text\" size=\"3\" VALUE =\"--\"  NAME=\"b01\"   onClick=\"SetBingoNum('01');\"  onMouseover=\"MOverB('01');\"  onMouseout=\"MOnB('01');\" >\n";
//	$Fidn02img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b02\"  onClick=\"SetBingoNum('02');\"  onMouseover=\"MOverB('02');\"  onMouseout=\"MOnB('02');\"  >\n";
//	$Fidn03img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b03\"  onClick=\"SetBingoNum('03');\"  onMouseover=\"MOverB('03');\"  onMouseout=\"MOnB('03');\" >\n";
//	$Fidn04img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b04\"  onClick=\"SetBingoNum('04');\"  onMouseover=\"MOverB('04');\"  onMouseout=\"MOnB('04');\" >\n";
//	$Fidn05img =  "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b05\" onClick=\"SetBingoNum('05');\"  onMouseover=\"MOverB('05');\"  onMouseout=\"MOnB('05');\" >\n";
//	$Fidn06img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b06\"  onClick=\"SetBingoNum('06');\"  onMouseover=\"MOverB('06');\"  onMouseout=\"MOnB('06');\" >\n";
//	$Fidn07img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b07\"  onClick=\"SetBingoNum('07');\"  onMouseover=\"MOverB('07');\"  onMouseout=\"MOnB('07');\" >\n";
//	$Fidn08img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b08\"  onClick=\"SetBingoNum('08');\"  onMouseover=\"MOverB('08');\"  onMouseout=\"MOnB('08');\" >\n";
//	$Fidn09img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b09\"  onClick=\"SetBingoNum('09');\"  onMouseover=\"MOverB('09');\"  onMouseout=\"MOnB('09');\" >\n";
//	$Fidn10img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b10\"  onClick=\"SetBingoNum('10');\"  onMouseover=\"MOverB('10');\"  onMouseout=\"MOnB('10');\" >\n";
//	$Fidn11img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b11\"  onClick=\"SetBingoNum('11');\"  onMouseover=\"MOverB('11');\"  onMouseout=\"MOnB('11');\" >\n";
//	$Fidn12img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b12\"  onClick=\"SetBingoNum('12');\"  onMouseover=\"MOverB('12');\"  onMouseout=\"MOnB('12');\" >\n";
//	$Fidn13img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b13\"  onClick=\"SetBingoNum('13');\"  onMouseover=\"MOverB('13');\"  onMouseout=\"MOnB('13');\" >\n";
//	$Fidn14img =  "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b14\" onClick=\"SetBingoNum('14');\"  onMouseover=\"MOverB('14');\"  onMouseout=\"MOnB('14');\" >\n";
//	$Fidn15img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b15\"  onClick=\"SetBingoNum('15');\"  onMouseover=\"MOverB('15');\"  onMouseout=\"MOnB('15');\" >\n";
//	$Fidn16img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b16\"  onClick=\"SetBingoNum('16');\"  onMouseover=\"MOverB('16');\"  onMouseout=\"MOnB('16');\" >\n";
//	$Fidn17img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b17\"  onClick=\"SetBingoNum('17');\"  onMouseover=\"MOverB('17');\"  onMouseout=\"MOnB('17');\" >\n";
//	$Fidn18img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b18\"  onClick=\"SetBingoNum('18');\"  onMouseover=\"MOverB('18');\"  onMouseout=\"MOnB('18');\" >\n";
//	$Fidn19img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b19\"  onClick=\"SetBingoNum('19');\"  onMouseover=\"MOverB('19');\"  onMouseout=\"MOnB('19');\" >\n";
//	$Fidn20img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b20\"  onClick=\"SetBingoNum('20');\"  onMouseover=\"MOverB('20');\"  onMouseout=\"MOnB('20');\" >\n";
//	$Fidn21img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b21\"  onClick=\"SetBingoNum('21');\"  onMouseover=\"MOverB('21');\"  onMouseout=\"MOnB('21');\" >\n";
//	$Fidn22img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b22\"  onClick=\"SetBingoNum('22');\"  onMouseover=\"MOverB('22');\"  onMouseout=\"MOnB('22');\" >\n";
//	$Fidn23img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b23\"  onClick=\"SetBingoNum('23');\"  onMouseover=\"MOverB('23');\"  onMouseout=\"MOnB('23');\"  >\n";
//	$Fidn24img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b24\"  onClick=\"SetBingoNum('24');\"  onMouseover=\"MOverB('24');\"  onMouseout=\"MOnB('24');\" >\n";
//	$Fidn25img = "<INPUT TYPE=\"text\" size=\"3\"  VALUE =\"--\"  NAME=\"b25\"  onClick=\"SetBingoNum('25');\"  onMouseover=\"MOverB('25');\"  onMouseout=\"MOnB('25');\" >\n";


//	$htmlbody .= "          <td><br>\n";
	$htmlbody .= "$Keibanam 参加手続きはこちらです！ \n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<input type=text  size=50 value=\"01 の番号を設定してください。\" name=bxx  \n";
//	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#3333FF;border:0 solid #3300FF;\"\n";
	$htmlbody .= " ><br>\n";
	if ($Trktim >= '21:00:00' and $Trktim <= '21:59:59' ){
		$htmlbody .= "<br><font size=\"3\" color=#0000FF><b>今回のビンゴは締め切られました。現在は、次のビンゴの準備をしています。<br>現在は、ビンゴカードを設定、または取り消しすることができません。<br>ビンゴカードを設定できる時間帯 22:00～（翌日）20:59 で設定、または取り消ししてください。</b></font><br><br>\n";
	}
	$htmlbody .= "            <table width=\"100%\" border=\"1\" cellspacing=\"0\" cellpadding=\"0\">\n";
	$htmlbody .= "              <tr>\n";
	$htmlbody .= "                <td  width=\"320\">\n";

		$htmlbody .= "                  <table width=\"300\" height=\"300\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
		$htmlbody .= "                    <tr>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn01img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn02img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn03img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn04img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn05img</td>\n";
		$htmlbody .= "                    </tr>\n";
		$htmlbody .= "                    <tr>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn06img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn07img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn08img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn09img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn10img</td>\n";
		$htmlbody .= "                    </tr>\n";
		$htmlbody .= "                    <tr>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn11img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn12img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn13img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn14img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn15img</td>\n";
		$htmlbody .= "                    </tr>\n";
		$htmlbody .= "                    <tr>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn16img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn17img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn18img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn19img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn20img</td>\n";
		$htmlbody .= "                    </tr>\n";
		$htmlbody .= "                    <tr>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn21img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn22img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn23img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn24img</td>\n";
		$htmlbody .= "                      <td width=\"60\" height=\"60\">$Fidn25img</td>\n";
		$htmlbody .= "                    </tr>\n";
		$htmlbody .= "                  </table>\n";



		$htmlbody .= "                </td>\n";


	$htmlbody .= "              </tr>\n";
	$htmlbody .= "              <tr>\n";








	$PistrBINGOID = $BingoID;
	$PistrMEMBID = $MembID;
	SQL_CHK_ANM3430_BINGOIDMEMBID($PiobjRDB_Database);
	if ($intRet == 0){
	#レースは、行われていない
//		$htmlbody .= "<font size=\"3\"><b>ツクル君のメールでビンゴのビンゴカードは参加手続きしていません。</b></font><br>\n";
//		$htmlbody .= "<font size=\"3\"><b>下記で、参加手続きすることが可能\です。</b></font><br>\n";

		$Fidkitaigp = floor($Gp*0.1);
		if ($Fidkitaigp < 1){
			$Fidkitaigp = $Gp;
		}



#		##前回のゲームでかけていたＧＰをデフォルトにします。
#
#		$PistrMEMBID = $MembID;
#		SQL_CHK_3430_MEMBID();
#		if ($intRet eq 0){
#		}else{
#			$ref = $sth->fetchrow_hashref();
#
#		       	$Fidkitaigp = $ref->{'FIDKITAIGP'};
#
#		}


		##前回のゲームでかけていたＧＰをデフォルトにします。

		$PistrMEMBID = $MembID;
		SQL_CHK_ANM3430_MAXBINGOIDMEMBID($PiobjRDB_Database);
		if ($intRet == 0){
		}else{
			$ref = mysql_fetch_array($sth);

		       	$MaxbingoID = $ref['MAXBINGOID'];

			$PistrBINGOID = $MaxbingoID;
			$PistrMEMBID = $MembID;
			SQL_CHK_ANM3430_BINGOIDMEMBID($PiobjRDB_Database);
			if ($intRet == 0){
			}else{
				$ref = mysql_fetch_array($sth);

				$Fidkitaigp = $ref['FIDKITAIGP'];
			}


		}



	}else{
	#レースが行われていた。
		$ref = mysql_fetch_array($sth);

	       	$Fidkitaigp = $ref['FIDKITAIGP'];
		
	}






	$htmlbody .= "                <td  align=\"left\" valign=\"top\">\n";


	$htmlbody .= "<strong><font color=\"#000000\" size=\"4\">あなたのかけるＧＰ：</font></strong> \n";
	$htmlbody .= "半角数字<br>\n";
	$htmlbody .= "<input type=text name=\"FIDKITAIGP\" value=\"$Fidkitaigp\" size=\"8\"\n";
	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
//	$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
//	$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
//	$htmlbody .= " onMouseOver=\"this.focus()\" \n";
	$htmlbody .= ">\n";

//	$htmlbody .= "<input type=hidden name=\"FIDKITAIGP\" value=\"1000000\">\n";


	$htmlbody .= "<b>GPかける</b><br>\n";
//	$htmlbody .= "<input type=button  value=\"参加する\" name=bsubmit onClick=\"SetBingoNums()\" \n";
	$htmlbody .= "<input type=image  src=\"smfimage/sanka_1.png\" width=\"60\" name=bsubmit onClick=\"SetBingoNums()\" \n";
//	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
//	$htmlbody .= "<br>\n";
//	$htmlbody .= "取り消して、再度応募する場合も、「参加する」ボタンを押してください。<br>\n";
//	$htmlbody .= "<br>\n";
//	$htmlbody .= "<input type=button  value=\"取り消す\" name=csubmit onClick=doIt('',''); \n";
	$htmlbody .= "<image  src=\"smfimage/torikesu_1.png\" width=\"60\" name=csubmit onClick=doIt('',''); \n";
//	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
//	$htmlbody .= "<br>\n";
//	$htmlbody .= "<input type=button  value=\"運に任せる\" name=bsubmit onClick=\"SetBingoNumsDef()\" \n";
	$htmlbody .= "<image  src=\"smfimage/omakase_1.png\" width=\"60\"  name=bsubmit onClick=\"SetBingoNumsDef()\" \n";
//	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
//	$htmlbody .= "<br>\n";
//	$htmlbody .= "<input type=\"reset\" name=\"reset\" value=\"リセット\" onClick=\"SetBingoNumsCls()\" \n";
	$htmlbody .= "<image  src=\"smfimage/reset_1.png\" width=\"60\"  name=reset onClick=\"SetBingoNumsCls()\" \n";
//	$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000;border:1 solid #6633FF; background-color:#009900; color:#FFFFFF\"\n";
	$htmlbody .= ">\n";
	$htmlbody .= "<br>\n";
//	$htmlbody .= "※「運に任せる」を押すと<br>勝手に番号配置します。<br>\n";
	$htmlbody .= "※ 取り消して、再度応募する場合も、「これで決定」ボタンを押してください。<br>\n";
	$htmlbody .= "※「おまかせカード」を押すと<br>勝手に番号配置します。その後、「これで決定」にタッチしてください。<br>\n";

	$htmlbody .= " </td>\n";

	$htmlbody .= "              </tr>\n";
	$htmlbody .= "              <tr>\n";

	$htmlbody .= " <td>\n";





//今回の抽選番号をお知らせする機能
	if ($Coinhatudo == 4){
		$htmlbody .= "$Ksanmsg<br>\n";
//		$htmlbody .= "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";
//		$htmlbody .= "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
//		$htmlbody .= "  ┏━┓┏━┓┏━┓┏━┓<br>\n";
//		$htmlbody .= "  ┃$TyusenF1┃┃$TyusenF2┃┃$TyusenF3┃┃$TyusenF4┃<br>\n";
//		$htmlbody .= "  ┗━┛┗━┛┗━┛┗━┛<br>\n";
//		$htmlbody .= "              </font>\n";
		//$htmlbody .= "$TyusenF1 <br>\n";
		$htmlbody .= "<br>\n";

	}
	if ($Coinhatudo == 5){
		$htmlbody .= "$Ksanmsg<br>\n";
//		$htmlbody .= "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";
//		$htmlbody .= "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
//		$htmlbody .= "  ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
//		$htmlbody .= "  ┃$TyusenF1┃┃$TyusenF2┃┃$TyusenF3┃┃$TyusenF4┃┃$TyusenF5┃<br>\n";
//		$htmlbody .= "  ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
//		$htmlbody .= "              </font>\n";
		//$htmlbody .= "$TyusenF1 <br>\n";
		$htmlbody .= "<br>\n";

	}
	if ($Coinhatudo == 6){
		$htmlbody .= "$Ksanmsg<br>\n";
//		$htmlbody .= "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";
//		$htmlbody .= "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
//		$htmlbody .= "  ┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
//		$htmlbody .= "  ┃$TyusenF1┃┃$TyusenF2┃┃$TyusenF3┃┃$TyusenF4┃┃$TyusenF5┃┃$TyusenF6┃<br>\n";
//		$htmlbody .= "  ┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
//		$htmlbody .= "              </font>\n";
		//$htmlbody .= "$TyusenF1 <br>\n";
		$htmlbody .= "<br>\n";

	}
	if ($Coinhatudo == 7){
		$htmlbody .= "$Ksanmsg<br>\n";
//		$htmlbody .= "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";
//		$htmlbody .= "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
//		$htmlbody .= "  ┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
//		$htmlbody .= "  ┃$TyusenF1┃┃$TyusenF2┃┃$TyusenF3┃┃$TyusenF4┃┃$TyusenF5┃┃$TyusenF6┃┃$TyusenF7┃<br>\n";
//		$htmlbody .= "  ┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
//		$htmlbody .= "              </font>\n";
		//$htmlbody .= "$TyusenF1 <br>\n";
		$htmlbody .= "<br>\n";

	}
	if ($Coinhatudo == 12){
		$htmlbody .= "$Ksanmsg<br>\n";
//		$htmlbody .= "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";
//		$htmlbody .= "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
//		$htmlbody .= "  ┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
//		$htmlbody .= "  ┃$TyusenF1┃┃$TyusenF2┃┃$TyusenF3┃┃$TyusenF4┃┃$TyusenF5┃┃$TyusenF6┃┃$TyusenF7┃<br>\n";
//		$htmlbody .= "  ┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
//		$htmlbody .= "              </font>\n";
//		$htmlbody .= "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
//		$htmlbody .= "  ┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
//		$htmlbody .= "  ┃$TyusenF8┃┃$TyusenF9┃┃$TyusenF10┃┃$TyusenF11┃┃$TyusenF12┃<br>\n";
//		$htmlbody .= "  ┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
//		$htmlbody .= "              </font>\n";
		//$htmlbody .= "$TyusenF1 <br>\n";
		$htmlbody .= "<br>\n";

	}

	if ($Coinhatudo == 15){
		$htmlbody .= "$Ksanmsg<br>\n";
//		$htmlbody .= "下記は、第 $BingoID 回 でオープンされる番号です。<br>\n";
//		$htmlbody .= "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
//		$htmlbody .= "  ┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
//		$htmlbody .= "  ┃$TyusenF1┃┃$TyusenF2┃┃$TyusenF3┃┃$TyusenF4┃┃$TyusenF5┃┃$TyusenF6┃┃$TyusenF7┃<br>\n";
//		$htmlbody .= "  ┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
//		$htmlbody .= "              </font>\n";
//		$htmlbody .= "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
//		$htmlbody .= "  ┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓┏━┓<br>\n";
//		$htmlbody .= "  ┃$TyusenF8┃┃$TyusenF9┃┃$TyusenF10┃┃$TyusenF11┃┃$TyusenF12┃┃$TyusenF13┃┃$TyusenF14┃<br>\n";
//		$htmlbody .= "  ┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛┗━┛<br>\n";
//		$htmlbody .= "              </font>\n";
//		$htmlbody .= "              <font face=\"ＭＳ ゴシック, Osaka\" size=2>\n";
//		$htmlbody .= "  ┏━┓<br>\n";
//		$htmlbody .= "  ┃$TyusenF15┃<br>\n";
//		$htmlbody .= "  ┗━┛<br>\n";
//		$htmlbody .= "              </font>\n";
		//$htmlbody .= "$TyusenF1 <br>\n";
		$htmlbody .= "<br>\n";

	}


	$htmlbody .= $KONYokokutable;

	$htmlbody .= "ビンゴカードは、上記の５×５のマス目です。<br>上記の<font color=#FF0000>マスを指でタッチ</font>して、01～25までの番号をあなたが設定してください。<br>\n";
//	$htmlbody .= "設定が完了したら、「参加する」ボタンを押してくださいね。<br>\n";
	$htmlbody .= "設定が完了したら、「これで決定」ボタンを押してくださいね。<br>\n";
	$htmlbody .= "<br>\n";
	$htmlbody .= "<font size=\"3\"><b>上記で 01～25 の番号を設定すると、01～25 までの25個の数字が自動抽選されて、オープンされていきます。番号抽選の回数は１５回です。</b></font><br>\n";
	#$htmlbody .= "<font size=\"3\"><b>抽選メールは、４回目、８回目、１２回目の合計３回配信されます。</b></font><br>\n";
	$htmlbody .= "<font size=\"3\"><b>番号の抽選メールは、番号抽選の回数が８回目、１２回目、１５回目の合計３回配信されます。</b></font><br>\n";
	#$htmlbody .= "<font size=\"3\"><b>22:00～13:00 までがビンゴカードを参加手続き、または取り消しできる時間帯です。</b></font><br>\n";
	$htmlbody .= "<font size=\"3\"><b>抽選が開始されるまではいつでも取り消しできます。</b></font><br>\n";

	$htmlbody .= " </td>\n";

	$htmlbody .= "              </tr>\n";
	$htmlbody .= "            </table>\n";
//	$htmlbody .= "            </table></td>\n";


	$htmlbody .= "</FORM>\n";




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
