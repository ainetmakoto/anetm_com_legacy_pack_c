var aweb_sccnt=0;
var aweb_sccntmax=57 - 1;
var aweb_timeval=25;
var aweb_ccountr=0;
var aweb_ccountg=0;
var aweb_ccountb=0;
var aweb_ccountradd=16;
var aweb_ccountgadd=16;
var aweb_ccountbadd=16;

var aweb_msg = new Array(aweb_sccntmax);
aweb_msg[0]="ツクル君の独り言！過去の放送 ON AIR！ ";
aweb_msg[1]="ツクル君の独り言 Vol.114   2005/09/27 ";
aweb_msg[2]="ツクル君「 こんちは！・・・　」 ";
aweb_msg[3]="ツクル君「 秋ですね！・・・ 」 ";
aweb_msg[4]="ツクル君「 ・・・ 」 ";
aweb_msg[5]="ツクル君「 失礼しました！・・・ 」 ";
aweb_msg[6]="ツクル君「 ・・・ 」 ";
aweb_msg[7]="ツクル君「 そーいえば、ツクル君のメールでビンゴ！って ";
aweb_msg[8]="           ありますよね・・・ 」 ";
aweb_msg[9]="ツクル君「 ビンゴの状況をランキング形式で、少し覗いて見たいですねっ・・・ 」 ";
aweb_msg[10]="七福神「  おお、そうじゃのぉ・・・　」 ";
aweb_msg[11]="七福神「  ビンゴされた方のビンゴの達成回数ランキングでも見てみるぞよ・・・　」 ";
aweb_msg[12]="七福神「  1158 回 から 1258 回 まで 過去100ゲーム中のビンゴの達成回数と、 ";
aweb_msg[13]="          ビンゴラインの総数のランキングじゃっ・・・　」 ";
aweb_msg[14]="       順位   ハンドル名         ビンゴの達成回数   ビンゴラインの総数 ";
aweb_msg[15]="       ------+-----------------+------------------+------------------- ";
aweb_msg[16]="         1 位 姫♪                 74 回ビンゴ達成   ビンゴ数 85 ";
aweb_msg[17]="         2 位 takabow              73 回ビンゴ達成   ビンゴ数 96 ";
aweb_msg[18]="         3 位 banri                72 回ビンゴ達成   ビンゴ数 94 ";
aweb_msg[19]="         4 位 strider              70 回ビンゴ達成   ビンゴ数 83 ";
aweb_msg[20]="         5 位 堕爾絵瑠             69 回ビンゴ達成   ビンゴ数 88 ";
aweb_msg[21]="         5 位 ひこしゃん           69 回ビンゴ達成   ビンゴ数 87 ";
aweb_msg[22]="         5 位 kn0920               69 回ビンゴ達成   ビンゴ数 81 ";
aweb_msg[23]="         6 位 ハハルル             68 回ビンゴ達成   ビンゴ数 86 ";
aweb_msg[24]="         7 位 みつね               67 回ビンゴ達成   ビンゴ数 90 ";
aweb_msg[25]="         7 位 ジャッキー大山       67 回ビンゴ達成   ビンゴ数 90 ";
aweb_msg[26]="         7 位 ドジマサ             67 回ビンゴ達成   ビンゴ数 87 ";
aweb_msg[27]="         7 位 chako                67 回ビンゴ達成   ビンゴ数 86 ";
aweb_msg[28]="         7 位 mmm                  67 回ビンゴ達成   ビンゴ数 85 ";
aweb_msg[29]="         7 位 せこやん             67 回ビンゴ達成   ビンゴ数 83 ";
aweb_msg[30]="         7 位 ハンブル             67 回ビンゴ達成   ビンゴ数 82 ";
aweb_msg[31]="         7 位 かず                 67 回ビンゴ達成   ビンゴ数 81 ";
aweb_msg[32]="ツクル君「 過去１００回のゲームで、７割を超える、または近い達成率で ";
aweb_msg[33]="           ビンゴされてますね。　」 ";
aweb_msg[34]="七福神「  おおっ、そうじゃの・・・　」 ";
aweb_msg[35]="七福神「  あとは、ビンゴラインの総数（ビンゴラインの数） ";
aweb_msg[36]="          90近くが目立つかのぉ・・・　」 ";
aweb_msg[37]="七福神「  まぁ、このランキングは、ラッキーラインや、 ";
aweb_msg[38]="          ビンゴボーナスによる獲得したＧＰでのランキングじゃないので、 ";
aweb_msg[39]="          必ずしも獲得したＧＰの高い順といったものではない・・・　」 ";
aweb_msg[40]="七福神「  おお、そうじゃ、今度はビンゴボーナスによる獲得したＧＰの ";
aweb_msg[41]="          ランキングでも見てみるかのぉ・・・　」 ";
aweb_msg[42]="ツクル君「 はい・・・ 」 ";
aweb_msg[43]="七福神「  連日ご参加頂いて、有難うぞよ・・・　」 ";
aweb_msg[44]="七福神「 ・・・　」 ";
aweb_msg[45]="七福神「 さぁ、どうなるか・・・　」 ";
aweb_msg[46]="七福神「 お楽しみじゃっ！ 」 ";
aweb_msg[47]="七福神「 それでは、またのっ！　」 ";
aweb_msg[48]="七福神は、そういい残すと、去っていった。 ";
aweb_msg[49]="ツクル君「 あっ、あっ！行っちゃたよ・・・　」 ";
aweb_msg[50]="ツクル君「 えーっと、 ";
aweb_msg[51]="　　　　　　ツクル君のメールでビンゴ！のメニューから・・・　」 ";
aweb_msg[52]="ツクル君「 いつでも、毎日幸福が訪れるよう、祈ってるからねっ 」 ";
aweb_msg[53]="ツクル君「 それではっ 」 ";
aweb_msg[54]="今後も面白い内容や役に立つ裏情報を放送！ ";
aweb_msg[55]="ツクル君の独り言がラジオステーションとして開局！？ ";
aweb_msg[56]="バーチャルコネクション";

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

document.write ('<DIV id=\"aweb_1\" style=\"position: absolute; left : 450px; top : 180px; width : 400px; height : 80px; clip: rect(0px 400px 36px 0px)}\">\n');
document.write ('           <DIV ID=\"aweb_uma2\" style=\"position:absolute;visibility:visible\">\n');

document.write ('          <input type=text name=aweb_win  size=80 \n');
document.write ('style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:9pt;color:#FFFFFF;border:0 solid #FFFFFF; background-color:#FFFFFF;\"\n');
document.write (' value="ツクル君の独り言！過去の放送 ON AIR！"\n');
document.write (' >\n');

document.write ('<br>\n');
document.write ('           </DIV>\n');
document.write ('           </DIV>\n');
setTimeout("aweb_umaMainUmalace()", 25);
