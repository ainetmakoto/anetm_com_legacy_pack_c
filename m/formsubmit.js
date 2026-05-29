//É{É^ÉììÆçÏJavaScript 20070320

var subCheckFlg = false;

function subCheck(){
	if (subCheckFlg){
		return false;
	}else{
		subCheckFlg = true;
		return true;
	}
}

function tdSelid(objname){ 

	var form = testform;
	document.all(objname).style.cursor = 'default'; 
	document.all(objname).bgColor = "#99FFFF"; 
}

function tdSel(obj){ 
	if (!obj.contains(event.fromElement)){ 
		obj.style.cursor = 'default'; 
		obj.bgColor = "#99FFFF"; 
	} 
}
function tdUnsel(obj){ 
	if (!obj.contains(event.toElement)){ 
		obj.style.cursor = 'default'; 
		obj.bgColor = ""; 
	}
}
function tdUnsel2(obj,cc){ 
	if (!obj.contains(event.toElement)){ 
		bb = new String(cc);
		obj.style.cursor = 'default'; 
		obj.bgColor = "#" + bb ; 
	}
}
