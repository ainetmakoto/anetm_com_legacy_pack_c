function EBISU_SetBingoNum_01(bobj){
var a=parseInt(document.FormEBISU_01.BAXX.value);
	if (document.FormEBISU_01.elements["b"+bobj].value == "--"){
		a = a + 1;
		b = 100 + a;
		theSTRB = new String(b);
		b = theSTRB.substr(1,2);
		document.FormEBISU_01.elements["b"+bobj].value = b;
		c = a + 1;
		b = 100 + c;
		theSTRB = new String(b);
		b = theSTRB.substr(1,2);
	if (a < 25){
		document.FormEBISU_01.bxx.value = "次の番号 "+ b + " を設定してください。";
	}else{
		document.FormEBISU_01.bxx.value = "設定完了！「参加する」ボタンを押してねっ。";
	}
	}
document.FormEBISU_01.BAXX.value=a;
}
function EBISU_SetBingoNums_01(){
var a=parseInt(document.FormEBISU_01.BAXX.value);
	if (a < 25){
	        if (a < 1){
		   a = 0;
	        }
		b = 100 + a + 1;
		theSTRB = new String(b);
		b = theSTRB.substr(1,2);

		//alert("次の番号 "+ b + " を設定してください。");
		//document.FormEBISU_01.bxx.value = "次の番号 "+ b + " を設定してください。";

		EBISU_SetBingoNumsDef_01();
		EBISU_SetBingoNums_01();

	}else{
	        document.FormEBISU_01.submit();
	}
}
function EBISU_doIt_01(stcall,act)
{
	document.FormEBISU_01.FIDKITAIGP.value = 0;
	document.FormEBISU_01.submit();
}
function EBISU_SetBingoNumsDef_01(){
var bingonum = new Array(25);
var bingonumget = new Array(25);
var a=0;
 for (i=1;i<26;i++){
  bingonum[i]=i;
 }
 for (i=1;i<26;i++){
  for (ii=1;ii<5000;ii++){
   myRnd = Math.floor(Math.random()*25); // 0～(myLine-1)の乱数を求める
   myRnd = myRnd+1;
   if (bingonum[myRnd]==0){;
   }else{ 
    bingonumget[i]=bingonum[myRnd];
    bingonum[myRnd]=0;
    break;
   }
  }
		a = a + 1;
		b = 100 + a;
		theSTRB = new String(b);
		b = theSTRB.substr(1,2);


		bo = 100 + bingonumget[i];
		theSTRB = new String(bo);
		bo = theSTRB.substr(1,2);

		document.FormEBISU_01.elements["b"+bo].value = b;
		c = a + 1;
		b = 100 + c;
		theSTRB = new String(b);
		b = theSTRB.substr(1,2);
	if (a < 25){
		document.FormEBISU_01.bxx.value = "次の番号 "+ b + " を設定してください。";
	}else{
		document.FormEBISU_01.bxx.value = "設定完了！「参加する」ボタンを押してねっ。";
	}
 }
document.FormEBISU_01.BAXX.value=a;
}




var subCheckFlg = false;
function EBISU_subCheck_01()
{
	if (subCheckFlg){
		return false;
	}else{
		subCheckFlg = true;
		return true;
	}
}


function EBISU_doLoadCookie_01(strobjName)
{
   objData = "";
   objName = strobjName;
   objCookie = document.cookie + ";";


   sta = objCookie.indexOf(objName);
   if (sta != -1){
     end = objCookie.indexOf(";",sta);
     objData = unescape(objCookie.substring(sta + objName.length,end));

   }
   return objData;

}

function EBISU_doDeleCookie_01(strobjName)
{
   objName = strobjName;
   document.cookie = objName + "=;expires=Thu,01-Jan-70 00:00:01 GMT";

}

function EBISU_doSaveCookie_01(strobjName,obj)
{
   objName = strobjName;
   objDay = 7;

   objPATHName = "/r/";
   objDOMAINName = "anetm.com";

   setDay = new Date();
   setDay.setTime(setDay.getTime()+(objDay*1000*60*60*24));
   strDay = setDay.toGMTString();

 
   document.cookie = objName + "=" + escape(obj) + ";expires=" + strDay + ";path=" + objPATHName + ";domain=" + objDOMAINName + ";";


}
