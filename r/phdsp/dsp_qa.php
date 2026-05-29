<?php
//sc=dsp_memkaiyaku
//登録解約画面を表示

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6010.php");
//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6012.php");

//require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLANM6330.php");

require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6970.php");
require_once("$PCSQLPATH/$PC_strRDB_Database/phsql/SQLRGM6972.php");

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
$htmlbody .= "                        <td><font color=\"#009900\" size= 4 ><b>ＥＢと七福神のメールでビンゴ！とは違うのですか・・・</b></font> \n";
$htmlbody .= "                        </td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/a.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td>ＥＢと七福神のメールでビンゴ！は、同じです。七福神のメールでビンゴ！を略して、ＥＢと呼んでいます。<b>E</b>-mail <b>B</b>ingo</td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                    </table>\n";
$htmlbody .= "					\n";
$htmlbody .= " <hr style=\"border: #009966; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\" >\n";
$htmlbody .= "\n";
$htmlbody .= "                    <table width=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td width=\"50\" height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/q.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td><font color=\"#009900\" size= 4 ><b>料金がかかるのですか・・・</b></font> \n";
$htmlbody .= "                        </td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/a.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td>\n";
$htmlbody .= "\n";
$htmlbody .= "七福神のメールでビンゴ！のサービスは、すべて無料です。入会費、年会費など一切ありません。七福神のメールでビンゴ！は、スポンサー様からのＤＭ広告等による収益で運営されています。このため、七福神のメールでビンゴ！のユーザー様宛てに、スポンサー様からＤＭ広告を配信させていただく場合がございます。\n";
$htmlbody .= "</td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                    </table>\n";
$htmlbody .= "					\n";
$htmlbody .= "\n";
$htmlbody .= " <hr style=\"border: #009966; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\" >\n";
$htmlbody .= "\n";
$htmlbody .= "                    <table width=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td width=\"50\" height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/q.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td><font color=\"#009900\" size= 4 ><b>ＢＰってなんですか・・・</b></font> \n";
$htmlbody .= "                        </td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/a.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td>\n";
$htmlbody .= "\n";
$htmlbody .= "ＢＰとは、ビンゴポイントの略称です。七福神のメールでビンゴ！では、この、ＢＰとういうビンゴポイントで、各種サービスを使用します。\n";
$htmlbody .= "サービスを使用している中で、ＢＰは、増えたり減ったりします。\n";
$htmlbody .= "毎月行われるＢＰランキングによる懸賞で、図書券があたります。\n";
$htmlbody .= "</td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                    </table>\n";
$htmlbody .= "					\n";
$htmlbody .= " <hr style=\"border: #009966; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\" >\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "                    <table width=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td width=\"50\" height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/q.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td><font color=\"#009900\" size= 4 ><b>七福神のメールでビンゴをしたいのですが、どのようにしてはじめればよいのでしょうか・・・</b></font> \n";
$htmlbody .= "                        </td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/a.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td>\n";
$htmlbody .= "\n";
$htmlbody .= "                    まず、七福神のメールでビンゴ！のユーザー登録が必要です。<br>\n";
$htmlbody .= "                    その後、ログイン後、ゲームを開始できます。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    【以下は、その手順のご説明です】<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    ゲームを開始するためには、まず、次のページより<br>\n";
$htmlbody .= "                    メールアドレスと、パスワードをご入力していただき、<br>\n";
$htmlbody .= "                    ユーザールームにログインする必要があります。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    <a href=\"".$PCPHPNAME_00."?SC=dsp_login\">ログイン画面</a><br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    ここでの、メールアドレスとパスワードは、お客様がご登録なされました<br>\n";
$htmlbody .= "                    メールアドレスとパスワードです。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    ↓↓↓↓↓↓　次のステップ　↓↓↓↓↓↓↓↓↓↓<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    ログインに成功すると、お客様専用のユーザールームが表示されます。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    そこで、画面中にある<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    ○七福神のメールでビンゴ<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    をマウスでクリックしていただければ、<br>\n";
$htmlbody .= "                    ゲームの詳細メニューが、表示されます。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    ↓↓↓↓↓↓　次のステップ　↓↓↓↓↓↓↓↓↓↓<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    ゲームの詳細メニューが、表示された後、画面中にある<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    ０１番～２５番までの番号を設定した後に、<br>\n";
$htmlbody .= "                    「参加する」 <br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    をマウスでクリックしていただければ、ゲーム開始です。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "  </td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                    </table>\n";
$htmlbody .= "					\n";
$htmlbody .= " <hr style=\"border: #009966; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\" >\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "                    <table width=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td width=\"50\" height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/q.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td><font color=\"#009900\" size= 4 ><b>毎月ＢＰが５０％カットされる。</b></font> \n";
$htmlbody .= "                        </td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/a.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td>\n";
$htmlbody .= "                  毎月月初めに、累積ＢＰが初期化されます。（毎月１日）<br>\n";
$htmlbody .= "                  これにより、新規参加者にもチャンスがあります！。<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                  累積ＢＰは、毎月１日の日に、５０％がカットされます。（１３，０００ＢＰを超える方が対象で、一律です）<br>\n";
$htmlbody .= "                  ※これは、後に予定している累積ＢＰのランキング懸賞のためです（毎年１２月末締め）。ご了承ください。<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                  例えば、１００，０００ＢＰ持っている場合は、その半分の、５０，０００ＢＰが減算され、<br>\n";
$htmlbody .= "                  その月のスタートＢＰは、１００，０００ＢＰ－５０，０００ＢＰ＝５０，０００ＢＰとなります。<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                  カット（初期化による減算）の値は、当月のＢＰランキングへ加算されることはないので、<br>\n";
$htmlbody .= "                  直接月間ＢＰランキングへ影響を与えることは、ありません。ご安心下さい。<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                  トップの方も気が抜けないドキドキ感！さらに出始めの方にもチャンスありです！<br>\n";
$htmlbody .= "                  <br>\n";
$htmlbody .= "                  \n";
$htmlbody .= "</td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                    </table>\n";
$htmlbody .= "					\n";
$htmlbody .= " <hr style=\"border: #009966; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\" >\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "                    <table width=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td width=\"50\" height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/q.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td><font color=\"#009900\" size= 4 ><b>ＥＢ　ＭＡＩＬ（七福神のメールでビンゴ！会報誌）の購読を解除したい</b></font> \n";
$htmlbody .= "                        </td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/a.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td>\n";
$htmlbody .= "                    ＥＢ　ＭＡＩＬは、会員の皆様に重要なお知らせをお伝えしているためＥＢ　ＭＡＩＬのみの解除は出来ません。解除をご希望の方は、残念ながら退会して頂く事となります。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    ＥＢ　ＭＡＩＬ（七福神のメールでビンゴ！会報誌）の購読を解除したい場合は、退会手続きをお願いいたします。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    退会される場合、今まで貯めて頂いたＢＰ、現在行っている懸賞の当選の権利等、すべて抹消されます。 当選されて、発送準備中でも発送されません。<br>\n";
$htmlbody .= "                    ご理解の程、よろしくお願いいたします。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    また、セキュリティ（個人情報保護）の規定上、退会処理はご自分で行って頂く事になっております。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    お手数ですが、七福神のメールでビンゴ！<a href=\"".$PCPHPNAME_00."?SC=dsp_login\">ログイン画面</a>からログインして頂き、メニュー「退会」から手続きをお願いします。<br>\n";
$htmlbody .= "</td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                    </table>\n";
$htmlbody .= "					\n";
$htmlbody .= " <hr style=\"border: #009966; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\" >\n";
$htmlbody .= "\n";
$htmlbody .= "\n";
$htmlbody .= "                    <table width=\"100%\" border=\"0\" cellpadding=\"0\" cellspacing=\"0\">\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td width=\"50\" height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/q.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td><font color=\"#009900\" size= 4 ><b>七福神のメールでビンゴ！（ＥＢ）を退会したい</b></font> \n";
$htmlbody .= "                        </td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                      <tr>\n";
$htmlbody .= "                        <td height=\"50\" align=\"left\" valign=\"top\"><img src=\"images/a.gif\" width=\"50\" height=\"50\"></td>\n";
$htmlbody .= "                        <td>\n";
$htmlbody .= "                    退会される場合、今まで貯めて頂いたＢＰ、現在行っている懸賞の当選の権利等、すべて抹消されます。当選されて、発送準備中でも発送されません。ご理解の程、よろしくお願いいたします。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    また、セキュリティ（個人情報保護）の規定上、退会処理はご自分で行って頂く事になっております。<br>\n";
$htmlbody .= "                    <br>\n";
$htmlbody .= "                    お手数ですが、七福神のメールでビンゴ！<a href=\"".$PCPHPNAME_00."?SC=dsp_login\">ログイン画面</a>からログインして頂き、メニュー「退会」から手続きをお願いします。<br>\n";
$htmlbody .= "</td>\n";
$htmlbody .= "                      </tr>\n";
$htmlbody .= "                    </table>\n";
$htmlbody .= "					\n";
$htmlbody .= " <hr style=\"border: #009966; border-style: dotted; border-top-width: 2px; border-right-width: 2px; border-bottom-width: 2px; border-left-width: 2px\" >\n";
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
$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #009966;ime-mode:active;\"\n";
$htmlbody .= " onFocus=\"this.style.backgroundColor='#99FF99'\"\n";
$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
$htmlbody .= " onMouseOver=\"this.focus()\" \n";
$htmlbody .= ">\n";
$htmlbody .= "          <font color=\"#999999\"><br>\n";
$htmlbody .= "          例）びんご　太郎　\n";
$htmlbody .= "         \n";
$htmlbody .= "          </font></td>\n";
$htmlbody .= "      </tr>\n";
$htmlbody .= "\n";
$htmlbody .= "      <tr>\n";
$htmlbody .= "        <td align=\"right\" valign=\"middle\" bordercolor=\"#CCCCCC\" bgcolor=\"#FFFFFF\"><strong><font color=\"#000000\" size=\"4\">メールアドレス：</font></strong></td>\n";
$htmlbody .= "        <td><input type=\"text\" name=\"EMAIL\" size=\"30\"\n";
$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #009966;ime-mode:disabled;\"\n";
$htmlbody .= " onFocus=\"this.style.backgroundColor='#99FF99'\"\n";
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
$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:12pt;color:#000000;border:1 solid #009966;\"\n";
$htmlbody .= " onFocus=\"this.style.backgroundColor='#99FF99'\"\n";
$htmlbody .= " onBlur=\"this.style.backgroundColor='#FFFFFF'\"\n";
$htmlbody .= " onmouseover=\"this.focus()\" \n";
$htmlbody .= ">\n";
$htmlbody .= "                        <option selected>お選びください</option>\n";
$htmlbody .= "                        <option>七福神のメールでビンゴ！</option>\n";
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
$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:10pt;color:#000000;border:1 solid #009966;\"\n";
$htmlbody .= " onFocus=\"this.style.backgroundColor='#99FF99'\"\n";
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
$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000; background-color:#009966; color:#FFFFFF\"\n";
$htmlbody .= ">\n";
$htmlbody .= "                                <input type=\"reset\" name=\"reset\" value=\"やり直し\"\n";
$htmlbody .= "style=\"font-family:ＭＳ Ｐゴシック, Osaka;font-size:16pt;color:#000000; background-color:#009966; color:#FFFFFF\"\n";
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
