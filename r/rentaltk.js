myLine = 9;                               // 乱数の数
myMes = new Array(                        // 画像の設定
  "<img src=http://anetm.com/m/images/yoseia2.gif border=0 >",
  "<img src=http://anetm.com/m/images/yoseiwaraua2.gif border=0 >",
  "<img src=http://anetm.com/m/images/yoseisyocka2.gif border=0 >",
  "<img src=http://anetm.com/m/images/yoseinerua2.gif border=0 >",
  "<img src=http://anetm.com/m/images/seityoa1.gif border=0 >",
  "<img src=http://anetm.com/m/images/seityoa2.gif border=0 >",
  "<img src=http://anetm.com/m/images/seityoa3.gif border=0 >",
  "<img src=http://anetm.com/m/images/seityoa4.gif border=0 >",
  "<img src=http://anetm.com/m/images/saiseinerua2.gif border=0 >"
);
myRnd = Math.floor(Math.random()*myLine); // 0～(myLine-1)の乱数を求める
document.write(myMes[myRnd]);             // タグを侮ｦする
document.write('「 一回やってみようよ！ 」');
