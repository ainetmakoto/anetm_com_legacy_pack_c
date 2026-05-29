//ランダム画像動作JavaScript 20070320

//クッキー現存
function subIDSet(inObj){
   objData = "";
   objName = "age=";
   objCookie = document.cookie + ";";

   sta = objCookie.indexOf(objName);
   if (sta != -1){
     end = objCookie.indexOf(";",sta);
     objData = unescape(objCookie.substring(sta + objName.length,end));

   }
  inObj.value=objData;
  
}


//クッキーID記録(url->index.htm)
function subINIDSet(){
   var getINID = location.href.split("?")[1];
   document.write("getINID: " + getINID );

   if (getINID){

     objDay = 30;
     objPATHName = "/";
     objDOMAINName = location.hostname;
   
     setDay = new Date();
     setDay.setTime(setDay.getTime()+(objDay*1000*60*60*24));
     strDay = setDay.toGMTString();
     objName = "age_ckid";
     document.cookie = objName + "=" + escape(getINID) + ";expires=" + strDay + ";path=" + objPATHName + ";domain=" + objDOMAINName + ";";
  }
}


//クッキーID取得(index.htm->regkakunin.htm(cgi))
function subINIDGet(inObj){
  objData = "";
   objName = "age_ckid=";
   objCookie = document.cookie + ";";

   sta = objCookie.indexOf(objName);
   if (sta != -1){
     end = objCookie.indexOf(";",sta);
     objData = unescape(objCookie.substring(sta + objName.length,end));

   }
  //document.Form.age_ckid.value=objData;
  //document.write("getINID: " + objData );
  inObj.value=objData;

}
