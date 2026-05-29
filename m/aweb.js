var aweb_sccnt=0;
var aweb_sccntmax=52 - 1;
var aweb_timeval=25;
var aweb_ccountr=0;
var aweb_ccountg=0;
var aweb_ccountb=0;
var aweb_ccountradd=16;
var aweb_ccountgadd=16;
var aweb_ccountbadd=16;

var aweb_msg = new Array(aweb_sccntmax);
aweb_msg[0]="ツクル君の独り言！過去の放送 ON AIR！ ";
aweb_msg[1]="ツクル君の独り言 Vol.56   2004/03/30 ";
aweb_msg[2]="こんにちは！「ツクル君の独り言」ご購読、ありがとうございます。 ";
aweb_msg[3]="さて、ツクル君からのお知らせです。 ";
aweb_msg[4]="ツクル君「 こんちはです！ 」 ";
aweb_msg[5]="ツクル君「 桜満開ですね・・・ 」 ";
aweb_msg[6]="ツクル君「 ・・・ 」 ";
aweb_msg[7]="ツクル君「 失礼しました・・・ 」 ";
aweb_msg[8]="ツクル君「 そういえば、ツクル君のパネラーって、 ";
aweb_msg[9]="            ２枚対のカードを揃えてオープン ";
aweb_msg[10]="            させていくんですよね・・・ 」 ";
aweb_msg[11]="七福神「 おお、そうじゃの。　」 ";
aweb_msg[12]="七福神「 最後のチャレンジゲームでは、 ";
aweb_msg[13]="         隠れている文字を出すために、パネルをはがしていくのじゃが、 ";
aweb_msg[14]="         はがれる順番は、 ";
aweb_msg[15]="         自分でパネルをオープンさせていった順番じゃっ。 」 ";
aweb_msg[16]="七福神「 じゃから、 ";
aweb_msg[17]="         文字ヒントを自分でコントロールする事もできるのじゃ。 」 ";
aweb_msg[18]="七福神「 なるべくパネルをはがさないようにして、 ";
aweb_msg[19]="         最後の回答を狙うことで高額ＧＰを獲得できるぞよ・・・。　」 ";
aweb_msg[20]="七福神「 まぁ、ここだけの話じゃが ";
aweb_msg[21]="         パネルをはがさなくとも、よーく見ると隙間から ";
aweb_msg[22]="         すこし見えるらしいが・・・　」 ";
aweb_msg[23]="ツクル君「 なるほど！ 」 ";
aweb_msg[24]="七福神「 そのせいか、 ";
aweb_msg[25]="         表示ポジションが毎回ズレているらしい・・・　」 ";
aweb_msg[26]="ツクル君「 あぁ、あのダンスしてる黄金の数字！ 」 ";
aweb_msg[27]="七福神「 ・・・　」 ";
aweb_msg[28]="七福神「 今回のゲームは、いかに覚えるかがポイントじゃの・・・　」 ";
aweb_msg[29]="七福神「 特に覚えやすい図柄を先に３つ、４つ覚えておけば、 ";
aweb_msg[30]="         残りは感でも十分 ";
aweb_msg[31]="　　　　 高配当のＧＰは狙えるかも知れんのぉ・・・　」 ";
aweb_msg[32]="七福神「 まぁ、音符や卵はひと目で見分けがつくじゃろう・・・　」 ";
aweb_msg[33]="七福神「 あと、うなっているツクル君・・・　」 ";
aweb_msg[34]="ツクル君「 うっしっしっし！ 」 ";
aweb_msg[35]="七福神「 ・・・　」 ";
aweb_msg[36]="七福神「 おっと、口がはずんでしもたわい・・・　」 ";
aweb_msg[37]="七福神「 さぁ、どうなるか・・・　」 ";
aweb_msg[38]="七福神「 お楽しみじゃっ！ 」 ";
aweb_msg[39]="七福神は、そういい残すと、去っていった。 ";
aweb_msg[40]="ツクル君「 あっ、あっ！行っちゃたよ・・・　」 ";
aweb_msg[41]="ツクル君「 ドキドキ・・・　」 ";
aweb_msg[42]="ツクル君「 えーっと、 ";
aweb_msg[43]="　　　　　　ツクル君のパネラー！のメニューから・・・　」 ";
aweb_msg[44]="ツクル君「 いつでも、毎日幸福が訪れるよう、祈ってるからねっ 」 ";
aweb_msg[45]="ツクル君「 それではっ 」 ";
aweb_msg[46]="今後も面白い内容や役に立つ裏情報を放送！ ";
aweb_msg[47]="ツクル君の独り言がラジオステーションとして開局！？ ";
aweb_msg[48]="ツクル君のタロット占い！ ";
aweb_msg[49]="ツクル君の世直し旅！ ";
aweb_msg[50]="ツクル君「 待ち遠しいねっ 」";
aweb_msg[51]="バーチャルコネクション";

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
