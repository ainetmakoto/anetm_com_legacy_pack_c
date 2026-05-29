#!/usr/local/bin/perl
#これいこうは、メール発行サブルーチン##############################
##########################################
#  ユーザー追加のお知らせ  2000.01.24
#
#	引数 IN   なし
#	引数 OUT  なし
#	
#	備考	
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub MAIL_MEMBTRKCMP {


	$recipient = $Email;
	#$Head = "VirtualConnection（バーチャルコネクション）に登録ありがとうございます。";
	$Head = "【VCON】懸賞 ご応募ありがとうございます。";

#	use MIME::Base64;
#	$mimed = encode_base64($Head);
#
#	&jcode'convert(*Head, "jis");
#
#	chomp $mimed;
#	$Head = "=?ISO-2022-JP?B?".$mimed."?=";


	$Head = COV_ENCSUBJECT($Head);

	open MAIL , "| $sendmail -t " or die "メール送信処理失敗\n";

	print MAIL "From: $PCEMAIL_R110\n";
	print MAIL "To: $Email\n";
	#print MAIL "Bcc: $PCEMAIL_L100\n";
	print MAIL "Subject: $Head\n";

	if (length($Retmail) eq 0){
		print MAIL "Return-Path: $PCEMAIL_R110\n";
	}else{
		print MAIL "Return-Path: $Retmail\n";
	}

	if (length($Errmail) eq 0){
		print MAIL "Errors-To: $PCEMAIL_R110\n";
	}else{
		print MAIL "Errors-To: $Errmail\n";
	}


	print MAIL "Mime-Version: 1.0\n";
	print MAIL "Content-Transfer-Encoding: 7bit\n";
	print MAIL "Content-Type: text/plain; charset=\"ISO-2022-JP\"\n\n";

	$Mailbody = "\n";
	$Mailbody .= "\n";
	##$Mailbody .= "  $Hname 様\n";
	$Mailbody .= "  $Email 様\n";
	$Mailbody .= "\n";
	$Mailbody .= "このたびは、VirtualConnection（バーチャルコネクション）\n";
	$Mailbody .= "のレンタルキャンペーン懸賞へのご応募ありがとうございます。\n";
	$Mailbody .= "\n";
	$Mailbody .= "賞品 全国共通商品券 5,000円分\n";
	$Mailbody .= "抽選 5名様 :締め切り 2004/05/31 :発表\ 2004/06/02\n";
	$Mailbody .= "\n";
	$Mailbody .= "ご当選の際は、このメールアドレス\n";
	$Mailbody .= "$Email 宛へご連絡差し上げます。\n";
	$Mailbody .= "それでは、当選発表\を楽しみにお待ちください。\n";
	$Mailbody .= "\n";

	#$Mailbody .= "★さらに！ビンゴゲームなどで賞品が狙い取り！\n";
	#$Mailbody .= "いますぐ、mailto:mri\@anetm.com?subject=VCON&body=oubo ここからご応募ください！（完全無料）\n";
	#$Mailbody .= "\n";
	#$Mailbody .= "★さらにさらに！\n";
	#$Mailbody .= "mailto:rri\@anetm.com?subject=bingo&body=oubo ここでもビンゴゲームで当たり放題！\n";
	#$Mailbody .= "お見逃し泣く！（完全無料）ここからもご応募ください！\n";
	#$Mailbody .= "\n";

	$Mailbody .= "★さら、さらに！下記は上記ＰＣ版です！賞品が狙い取り！\n";
	$Mailbody .= "是非、この機\会にご応募ください！（完全無料）懸賞つきエンタメサイト！\n";
	#$Mailbody .= "「バーチャルコネクション」、「七福神のメールでビンゴ！」\n";
	#$Mailbody .= "は、連日休まず開催中です！。\n";
	#$Mailbody .= "\n";
	#$Mailbody .= "  バーチャルコネクションには、エンターテイメントが満載です。\n";
	#$Mailbody .= "  ビンゴ、かけっこ、めくりっこ！育てゲームも・・・\n";
	#$Mailbody .= "  さらに、ピース名鑑、カルトクイズ・・・\n";
	#$Mailbody .= "  エンターテイメントお楽しみいただきながら、賞品獲得が狙える\n";
	#$Mailbody .= "  サービスを提供しています。好きなお時間でお楽しみいただけます！\n";
	$Mailbody .= "┏━┓┏━┓┏━┓当たるキャンペーン開催中！ゲームで賞品獲得できる！\n";
	$Mailbody .= "┃図┃┃書┃┃券┃参加は、こちらまで http://anetm.com/m/\n";
	$Mailbody .= "┗━┛┗━┛┗━┛図書券 2,000円分 を５名様に毎月プレゼント！\n";
	$Mailbody .= "★バーチャルコネクション応募はここです → http://anetm.com/m/\n";
	#$Mailbody .= "七福神のメールでビンゴ応募はここです → http://anetm.com/r/\n";
	$Mailbody .= "\n";
	$Mailbody .= "\n";
	$Mailbody .= " ★七福神のメールでビンゴ！ ┏━┓┏━┓┏━┓「 毎月賞品狙い取り！ 」\n";
	$Mailbody .= "  当たる喜び体験できます！  ┃ビ┃┃ン┃┃ゴ┃┏━┓┏━┓┏━┓\n";
	$Mailbody .= "     ^O^!!\@BigCahnce        ┗━┛┗━┛┗━┛┃当┃┃た┃┃る┃\n";
	$Mailbody .= "４ラインなら、いきなり賞品ゲットも夢でない！  ┗━┛┗━┛┗━┛\n";
	$Mailbody .= "└─＞ 参加無料 http://anetm.com/r/  ← ご要望につき連日、終日開催中！\n";
	$Mailbody .= "\n";
	$Mailbody .= "さらに、あなたのコンテンツで懸賞付ビンゴゲームが無料で開催できます！\n";
	$Mailbody .= "是非、この機\会にお試しください。\n";
	$Mailbody .= "\n";
	$Mailbody .= "               $year 年 $mon 月 吉日 スタッフ一同\n";
	$Mailbody .= "------------------------------------------------------------\n";
	$Mailbody .= "１．応募日時\n";
	$Mailbody .= " $now \n";
	$Mailbody .= "\n";
	$Mailbody .= "２．チェックの内容\n";
	$Mailbody .= "$Melmagnames \n";
	$Mailbody .= "\n";
	$Mailbody .= "３．応募のIP\n";
	$Ipnam = $ENV{"REMOTE_ADDR"};
	$Mailbody .= "$Ipnam \n";
	$Mailbody .= "----------------------------------------------------------------------\n";
	$Mailbody .= "VirtualConnection事務局  $PCSSL_20/\n";
	$Mailbody .= "企画・運営：アイネットマコト\n";
	#$Mailbody .= "----------------------------------------------------------------------\n";
	#$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam2 」\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
	$Mailbody .= "　◆VirtualConnection（バーチャルコネクション）\n";
	$Mailbody .= "     E-mail: mailto:$PCEMAIL_R110\n";
	$Mailbody .= "\n";
	&jcode'convert(*Mailbody, "jis");

	print MAIL "$Mailbody\n";
	close(MAIL);

}
1;


