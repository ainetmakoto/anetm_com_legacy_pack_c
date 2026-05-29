var resstr="";
var chkflg=0;
function onChkMain() {
	onChkServer("udid");
	setTimeout("onChkMain();", 5000);
}
function onChkServer(udid)
{
    var data = "";
    data += "udid=" + udid + ".txt";
    sendRequest("POST", "./chk.php", data, false, callback);
}

// コールバック関数
function callback(xmlhttp)
{
    var result = document.getElementById("result");
    result.innerHTML = xmlhttp.responseText;
    resstr=xmlhttp.responseText;
    if (resstr=="1" && chkflg==0){
         chkflg=1;
	 window.alert("インストールでエラーが発生しています。申し訳ありませんが、最初からやり直してください。");
    }

} 
