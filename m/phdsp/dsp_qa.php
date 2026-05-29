<?php
//sc=dsp_memkaiyaku
//登録解約画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6012.php");

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6970.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6972.php");

$htmldatas = '';


/////////////

//require_once("./phdsp/chk_secure.php");



//$htmlbody .= $Hname."様<br />\n";


//$htmlbody .= "<br />\n";
//$htmlbody .= "<br />\n";

//Q&Aの説明です。


$htmlbody .= "                    <table width=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td width=\"50\" height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/q.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td><font color=\"#6633FF\" size= 4 ><b>ＶＣＯＮとバーチャルコネクションとは違うのですか・・・</b></font> \n";
$htmlbody .= "                        </td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/a.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td>ＶＣＯＮとバーチャルコネクションは、同じです。バーチャルコネクションを略して、ＶＣＯＮと呼んでいます。<b>V</b>irtual <b>CON</b>nection</td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                    </table>\n";
$htmlbody .= "					\n";
$htmlbody .= " <hr style=\"border: #9966FF; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\" >\n";
$htmlbody .= "\n";
$htmlbody .= "                    <table width=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td width=\"50\" height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/q.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td><font color=\"#6633FF\" size= 4 ><b>料金がかかるのですか・・・</b></font> \n";
$htmlbody .= "                        </td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/a.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td>\n";
$htmlbody .= "\n";
$htmlbody .= "バーチャルコネクションの基本サービスは、無料です。入会費、年会費はありません。バーチャルコネクションは、スポンサー様からのＤＭ広告等による収益で運営されています。このため、バーチャルコネクションのユーザー様宛てに、スポンサー様からＤＭ広告を配信させていただく場合がございます。\n";
$htmlbody .= "</td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                    </table>\n";
$htmlbody .= "					\n";
$htmlbody .= "\n";
$htmlbody .= " <hr style=\"border: #9966FF; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\" >\n";
$htmlbody .= "\n";
$htmlbody .= "                    <table width=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td width=\"50\" height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/q.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td><font color=\"#6633FF\" size= 4 ><b>ＧＰってなんですか・・・</b></font> \n";
$htmlbody .= "                        </td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/a.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td>\n";
$htmlbody .= "\n";
$htmlbody .= "ＧＰとは、グローバルポイントの略称です。バーチャルコネクションでは、この、ＧＰとういうグローバルポイントで、各種サービスを使用します。\n";
$htmlbody .= "サービスを使用している中で、ＧＰは、増えたり減ったりします。\n";
$htmlbody .= "毎月行われるＧＰランキングによる懸賞で、図書カードがあたります。\n";
$htmlbody .= "</td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                    </table>\n";
$htmlbody .= "					\n";
$htmlbody .= " <hr style=\"border: #9966FF; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\" >\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "                    <table width=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td width=\"50\" height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/q.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td><font color=\"#6633FF\" size= 4 ><b>毎月ＧＰが５０％カットされる。</b></font> \n";
$htmlbody .= "                        </td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/a.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td>\n";
$htmlbody .= "                  【 重 要 】<br>\n";
$htmlbody .= "                  月間ＧＰランキングで、<br>\n";
$htmlbody .= "                  図書カード 2,000円分 を５名様にプレゼント！<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                  従来からご要望が多かった「ランキング体系と、新規参加者へのチャンス拡大」<br>\n";
$htmlbody .= "                  を今回（2002/03 分)から導入する運びとなりました。<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                  そこで、今回から、ＧＰランキングの当選順位が変わります。<br>\n";
$htmlbody .= "                  中間ポイントに位置する方にもチャンスありです。<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                  １位 , ２位 , ７位 , ３３位 , ７７位 の方（同順の場合は抽選です。）[※2002/03 分から]<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                  さらに、毎月月初めに、累積ＧＰが初期化されます。（毎月１日）[※2002/04から]<br>\n";
$htmlbody .= "                  これにより、新規参加者にもチャンスがあります！。<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                  累積ＧＰは、毎月１日の日に、５０％がカットされます。（１３，０００ＧＰを超える方が対象で、一律です）<br>\n";
$htmlbody .= "                  ※これは、後に予定している累積ＧＰのランキング懸賞のためです（毎年１２月末締め）。ご了承ください。<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                  例えば、１００，０００ＧＰ持っている場合は、その半分の、５０，０００ＧＰが減算され、<br>\n";
$htmlbody .= "                  その月のスタートＧＰは、１００，０００ＧＰ－５０，０００ＧＰ＝５０，０００ＧＰとなります。<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                  カット（初期化による減算）の値は、当月のＧＰランキングへ加算されることはないので、<br>\n";
$htmlbody .= "                  直接月間ＧＰランキングへ影響を与えることは、ありません。ご安心下さい。<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                  トップの方も気が抜けないドキドキ感！さらに出始めの方にもチャンスありです！<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                  また、１３，０００ＧＰに満たない方も、１３，０００ＧＰまで回復いたしますので、チャレンジ再開できます。<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "</td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                    </table>\n";
$htmlbody .= "					\n";
$htmlbody .= " <hr style=\"border: #9966FF; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\" >\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "                    <table width=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td width=\"50\" height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/q.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td><font color=\"#6633FF\" size= 4 ><b>ＶＣＯＮ　ＭＡＩＬ（バーチャルコネクション会報誌）の購読を解除したい</b></font> \n";
$htmlbody .= "                        </td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/a.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td>\n";
$htmlbody .= "                    ＶＣＯＮ　ＭＡＩＬは、会員の皆様に重要なお知らせをお伝えしているためＶＣＯＮ　ＭＡＩＬのみの解除は出来ません。解除をご希望の方は、残念ながら退会して頂く事となります。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    ＶＣＯＮ　ＭＡＩＬ（バーチャルコネクション会報誌）の購読を解除したい場合は、退会手続きをお願いいたします。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    退会される場合、今まで貯めて頂いたＧＰ、現在行っている懸賞の当選の権利等、すべて抹消されます。 当選されて、発送準備中でも発送されません。<br>\n";
$htmlbody .= "                    ご理解の程、よろしくお願いいたします。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    また、セキュリティ（個人情報保護）の規定上、退会処理はご自分で行って頂く事になっております。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    お手数ですが、バーチャルコネクション<a href=\"".$PCPHPNAME_00."?SC=dsp_login\">ログイン画面</a>からログインして頂き、メニュー「退会」から手続きをお願いします。<br>\n";
$htmlbody .= "</td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                    </table>\n";
$htmlbody .= "					\n";
$htmlbody .= " <hr style=\"border: #9966FF; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\" >\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "                    <table width=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td width=\"50\" height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/q.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td><font color=\"#6633FF\" size= 4 ><b>バーチャルコネクション（ＶＣＯＮ）を退会したい</b></font> \n";
$htmlbody .= "                        </td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/a.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td>\n";
$htmlbody .= "                    退会される場合、今まで貯めて頂いたＧＰ、現在行っている懸賞の当選の権利等、すべて抹消されます。当選されて、発送準備中でも発送されません。ご理解の程、よろしくお願いいたします。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    また、セキュリティ（個人情報保護）の規定上、退会処理はご自分で行って頂く事になっております。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    お手数ですが、バーチャルコネクション<a href=\"".$PCPHPNAME_00."?SC=dsp_login\">ログイン画面</a>からログインして頂き、メニュー「退会」から手続きをお願いします。<br>\n";
$htmlbody .= "</td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                    </table>\n";
$htmlbody .= "					\n";
$htmlbody .= " <hr style=\"border: #9966FF; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\" >\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "<br />\n";
$htmlbody .= "<br />\n";
$htmlbody .= "上記に含まれないお問い合わせの場合は、下記フォームよりお問い合わせの内容をご記入の上「送信」ボタンを押して下さい。\n";
$htmlbody .= "内容によっては、お返事までお時間を頂く場合がございますが、予めご了承のほどお願い致します。\n";
$htmlbody .= "<br />\n";
$htmlbody .= "<br />\n";
$htmlbody .= "\n";
$htmlbody .= " <table width=\"90%\"  align=\"center\" cellpadding=\"0\" cellspacing=\"0\" style=\"border: #9999FF; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\" >\n";
$htmlbody .= "  <tr>\n";
$htmlbody .= "    <td>\n";
$htmlbody .= "	<table width=\"100%\" border=\"0\" >\n";
$htmlbody .= "        <tr> \n";
$htmlbody .= "          <td> \n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "                    <form name=\"FORM\" method=\"post\" action=\"".$PCPHPNAME_00."\">\n";
$htmlbody .= "                      <input type=\"hidden\" name=\"Action\" />\n";
$htmlbody .= "                      <input type=\"hidden\" name=\"SC\" value=\"dsp_toiawaseok\" />\n";
$htmlbody .= "                      <input type=\"hidden\" name=\"z\" value=\"no\"  />\n";
$htmlbody .= "        <br>\n";
$htmlbody .= "	<table width=\"100%\" border=\"0\" cellpadding=\"2\" cellspacing=\"0\" bordercolor=\"#CCCCCC\">\n";
$htmlbody .= "\n";
$htmlbody .= "      <tr>\n";
$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">あなたのお名前：</font></strong></td>\n";
$htmlbody .= "        <td><input type=\"text\" name=\"SIMEI\" size=\"30\"\n";
$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;ime-mode:active;\"\n";
$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
$htmlbody .= " onMouseOver=\"this.focus()\" \n";
$htmlbody .= ">\n";
$htmlbody .= "          <font color=\"#999999\"><br>\n";
$htmlbody .= "          例）ぶいこん　太郎　\n";
$htmlbody .= "         \n";
$htmlbody .= "          </font></td>\n";
$htmlbody .= "      </tr>\n";
$htmlbody .= "\n";
$htmlbody .= "      <tr>\n";
$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">メールアドレス：</font></strong></td>\n";
$htmlbody .= "        <td><input type=\"text\" name=\"EMAIL\" size=\"30\"\n";
$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;ime-mode:disabled;\"\n";
$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
$htmlbody .= " onMouseOver=\"this.focus()\" \n";
$htmlbody .= ">\n";
$htmlbody .= "          <font color=\"#999999\"><br>\n";
$htmlbody .= "          例）xx@anetm.com　\n";
$htmlbody .= "         \n";
$htmlbody .= "          </font></td>\n";
$htmlbody .= "      </tr>\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "      <tr>\n";
$htmlbody .= "        <td width=\"43%\" align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">ご質問は：</font></strong></td>\n";
$htmlbody .= "        <td width=\"57%\">\n";
$htmlbody .= "		                                <select name=\"JANRUNAM\" size=\"1\"\n";
$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #6633FF;\"\n";
$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
$htmlbody .= " onmouseover=\"this.focus()\" \n";
$htmlbody .= ">\n";
$htmlbody .= "                        <option selected>お選びください</option>\n";
$htmlbody .= "                        <option>ツクル君の育てゲーム</option>\n";
$htmlbody .= "                        <option>ツクル君の育てゲーム３</option>\n";
$htmlbody .= "                        <option>ツクル君のかけっこ！</option>\n";
$htmlbody .= "                        <option>ツクル君のメールでビンゴ</option>\n";
$htmlbody .= "                        <option>ツクル君のめくりっこ２！</option>\n";
$htmlbody .= "                        <option>ツクル君のパネラー</option>\n";
$htmlbody .= "                        <option>ツクル君の世直し旅</option>\n";
$htmlbody .= "                        <option>ツクル君のカルトクイズ</option>\n";
$htmlbody .= "                        <option>ツクル君のスピードくじ</option>\n";
$htmlbody .= "                        <option>ツクル君の独り言</option>\n";
$htmlbody .= "                        <option>バーチャルコネクション</option>\n";
$htmlbody .= "                        <option>メールマガジン</option>\n";
$htmlbody .= "                        <option>広告掲載</option>\n";
$htmlbody .= "                        <option>雑誌・取材</option>\n";
$htmlbody .= "                        <option>その他</option>\n";
$htmlbody .= "                                </select>\n";
$htmlbody .= "について<br>\n";
$htmlbody .= "</td>\n";
$htmlbody .= "      </tr>\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "      <tr>\n";
$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">ご質問の内容をお書き下さい：</font></strong></td>\n";
$htmlbody .= "        <td>\n";
$htmlbody .= "                      <textarea name=\"MAILNAIYO\" cols=\"30\" rows=\"8\"\n";
$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #6633FF;\"\n";
$htmlbody .= " onFocus=\"this.style.backgroundColor='#CCCCFF'\"\n";
$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
$htmlbody .= " onMouseOver=\"this.focus()\" wrap=\"hard\" \n";
$htmlbody .= "></textarea>\n";
$htmlbody .= "</td>\n";
$htmlbody .= "      </tr>\n";
$htmlbody .= "\n";
$htmlbody .= "   </table>\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "      <br>        <center>\n";
$htmlbody .= "          <font size=\"2\">\n";
$htmlbody .= "                                <input type=\"submit\" name=\"Submitm\" value=\"送信\" \n";
$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000; background-color:#9966FF; color:#FFFFFF\"\n";
$htmlbody .= ">\n";
$htmlbody .= "                                <input type=\"reset\" name=\"reset\" value=\"やり直し\"\n";
$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000; background-color:#9966FF; color:#FFFFFF\"\n";
$htmlbody .= ">\n";
$htmlbody .= "          </font>\n";
$htmlbody .= "        </center>\n";
$htmlbody .= "		      </form>\n";
$htmlbody .= "</td>\n";
$htmlbody .= "  </tr>\n";
$htmlbody .= "</table>\n";
$htmlbody .= "	</td>\n";
$htmlbody .= "  </tr>\n";
$htmlbody .= "</table>\n";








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
