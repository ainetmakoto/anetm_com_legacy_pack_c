var aweb_sccnt=0;
var aweb_sccntmax=4 - 1;
var aweb_timeval=25;
var aweb_ccountr=0;
var aweb_ccountg=0;
var aweb_ccountb=0;
var aweb_ccountradd=16;
var aweb_ccountgadd=16;
var aweb_ccountbadd=16;

var aweb_msg = new Array(aweb_sccntmax);
aweb_msg[0]="ツクル君「 連日 懸賞つきビンゴゲーム実施中！ 」 ";
aweb_msg[1]="ツクル君「 全国共通図書券2,000円分を3名様にランキング抽選でプレゼント！ 」 ";
aweb_msg[2]="ツクル君「 只今キャンペーン懸賞実施中！ 」 ";
aweb_msg[3]="ツクル君「 全国共通商品券5,000円分を3名様に抽選でプレゼント！ 」 ";

function aweb_umaMainUmalace()
{

    aweb_ccountr=aweb_ccountr+aweb_ccountradd;
    aweb_ccountg=aweb_ccountg+aweb_ccountgadd;
    aweb_ccountb=aweb_ccountb+aweb_ccountbadd;

    if (aweb_ccountr >255){
     aweb_ccountr=255;
     aweb_ccountradd=-16;
    }
    if (aweb_ccountg >255){
     aweb_ccountg=255;
     aweb_ccountgadd=-16;
    }
    if (aweb_ccountb >255){
     aweb_ccountb=255;
     aweb_ccountbadd=-16;
     aweb_timeval=1000;
     aweb_sccnt++;
     if (aweb_sccnt > aweb_sccntmax){
      aweb_sccnt=0;
     }
    }

    if (aweb_ccountr <0){
     aweb_ccountr=0;
     aweb_ccountradd=16;
    }
    if (aweb_ccountg <0){
     aweb_ccountg=0;
     aweb_ccountgadd=16;
    }
    if (aweb_ccountb <0){
     aweb_ccountb=0;
     aweb_ccountbadd=16;
     aweb_timeval=5000;
    }

    if(document.all){
     document.all["aweb_win"].style.color="rgb(" + aweb_ccountr + "," + aweb_ccountg + "," + aweb_ccountb +" )";
     document.all["aweb_win"].value=aweb_msg[aweb_sccnt];
    }
    if(document.layers){
     document.layers["aweb_win"].color = "rgb(" + aweb_ccountr + "," + aweb_ccountg + "," + aweb_ccountb +" )";
     document.layers["aweb_win"].value = aweb_msg[aweb_sccnt];
    }

    setTimeout("aweb_umaMainUmalace()", aweb_timeval);
    aweb_timeval=25;


}

document.write ('<DIV id=\"aweb_1\" style=\"position: absolute; left : 320px; top : 130px; width : 400px; height : 80px; clip: rect(0px 400px 36px 0px)}\">\n');
document.write ('           <DIV ID=\"aweb_uma2\" style=\"position:absolute;visibility:visible\">\n');

document.write ('          <input type=text name=aweb_win  size=80 \n');
document.write ('style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#9966FF;border:0 solid #FFFFFF; background-color:#FFFFFF;\"\n');
document.write (' value="ツクル君の独り言！ ON AIR！"\n');
document.write (' >\n');

document.write ('<br>\n');
document.write ('           </DIV>\n');
document.write ('           </DIV>\n');
setTimeout("aweb_umaMainUmalace()", 25);
