//ランダム画像動作JavaScript 20070320

//画像
function subDspRndImage00(){
	myLine = 3;                               // 乱数の数
	myMes = new Array(                        // 画像の設定
	  "<img src=./images/ikinukihead.gif border=0 >",
	  "<img src=./images/ikinukihead2a.gif border=0 >",
	  "<img src=./images/ikinukihead2b.gif border=0 >"
	);
	myRnd = Math.floor(Math.random()*myLine); // 0～(myLine-1)の乱数を求める
	document.write(myMes[myRnd]);             // タグを表示する
}
