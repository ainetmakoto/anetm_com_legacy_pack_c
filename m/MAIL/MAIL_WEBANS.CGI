#!/usr/local/bin/perl
#これいこうは、メール発行サブルーチン##############################
##########################################
#  メルマガテスト解答お知らせ  1999.12.31
#	
#
#	引数 IN   なし
#	引数 OUT  なし
#	
#	備考	システムログインのみ許す
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub MAIL_WEBANS {

###独り言取得ここから

	#ツクル君の独り言
	#配列全体を空のリストにする
	#@HITOROGOTOOderrnd = (); 
	splice (@HITOROGOTOOderrnd,0);

	$HITOROGOTOsthkeisairr=0;

	SQL_CHK_6140_MSGIDALL();
	$sthkeisai = $sth;


	while($ref = $sthkeisai->fetchrow_hashref()) {

	       	$VMsgnam = $ref->{'MSGNAM'};

		$HITOROGOTOsthkeisairr++;
		splice (@HITOROGOTOOderrnd ,$HITOROGOTOsthkeisairr,1,$VMsgnam);


	}

#		#メッセージの一覧を取得
#		$PistrMEMBID=$MembID;
#		SQL_CHK_6150_MSGIDALL();
#
#		while($ref = $sthkeisai->fetchrow_hashref()) {
#
#		       	$VMsgnam = $ref->{'MSGNAM'};
#
#			$HITOROGOTOsthkeisairr++;
#			splice (@HITOROGOTOOderrnd ,$HITOROGOTOsthkeisairr,1,$VMsgnam);
#
#
#		}
#
	#乱数
	$RndoderID= int(rand $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam=$HITOROGOTOOderrnd[$RndoderID];

###独り言取得ここまで

	#ヘッダ広告
	$Vtext='';
	#フッタ広告
	$Vtext2='';
	#広告をランダムにゲット
	#ヘッダに挿入する広告と、フッタに挿入する広告２種類（最大４掲載）を獲得するサブルーチン
	require "$PCMOJPATH/DSP/DSP_CMRNDOM2.CGI";
	DSP_CMRNDOM2();



	$Head = "【VCON】$Monsyunam 解答";
	##メール記録用
	$ISN_EMMAILOGEmsubject=$Head;

#	use MIME::Base64;
#	$mimed = encode_base64($Head);
#
#	&jcode'convert(*Head, "jis");
#
#	chomp $mimed;
#	$Head = "=?ISO-2022-JP?B?".$mimed."?=";
#

	$Head = COV_ENCSUBJECT($Head);

	open MAIL , "| $sendmail -t " or die "メール送信処理失敗\n";

	print MAIL "From: $PCEMAIL_R140\n";
	print MAIL "To: $Email\n";
#	print MAIL "Bcc: $PCEMAIL_L100\n";
	print MAIL "Subject: $Head\n";


	if (length($Retmail) eq 0){
		print MAIL "Return-Path: $PCEMAIL_R140\n";
	}else{
		print MAIL "Return-Path: $Retmail\n";
	}

	if (length($Errmail) eq 0){
		print MAIL "Errors-To: $PCEMAIL_R140\n";
	}else{
		print MAIL "Errors-To: $Errmail\n";
	}

	print MAIL "Mime-Version: 1.0\n";
	print MAIL "Content-Transfer-Encoding: 7bit\n";
	print MAIL "Content-Type: text/plain; charset=\"ISO-2022-JP\"\n";

	#乱数
	$RndoderID= int(rand $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam=$HITOROGOTOOderrnd[$RndoderID];

	#乱数
	$RndoderID= int(rand $HITOROGOTOsthkeisairr);
	$HITOROGOTOMsgnam2=$HITOROGOTOOderrnd[$RndoderID];

	#$Mailbody = "\n";
	#$Mailbody .= "\n";
	#$Mailbody .= "   ∧    \n";
	#$Mailbody .= " < ●))彡   ツクル君のカルトクイズ！ からのおしらせです。\n";
	#$Mailbody .= " mm====  \n";
	#$Mailbody .= "                         $year年 $mon月 $mday日 $hour時 $min分 $sec秒\n";
	#$Mailbody .= "\n";
	#$Mailbody .= "　　　　　　　　　　　　【試験区分：選択問題】\n";
	#$Mailbody .= "\n";
	#######$Mailbody .= "問題集ＩＤ：$MonsyuID\n";
	#######$Mailbody .= "ユーザーＩＤ:$MembID\n";
	$Mailbody .= "\n";
	$Mailbody .= "\n";
	$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$Mailbody .= "バーチャルコネクション  の「ツクル君のカルトクイズ！」\n";
	$Mailbody .= "   ∧        $now\n";
	$Mailbody .= " < ●))彡   ツクル君のカルトクイズ！のおしらせです。 \n";
	$Mailbody .= " mm====     Home:   http://anetm.com/m/ \n";
	$Mailbody .= "\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
	$Mailbody .= "\n";
	$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam 」\n";
	$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$Mailbody .= "● $Hname 様\n";
	$Mailbody .= "━━━━━━━━━━━━━━━━━━━━━━━━━━━━……‥‥・・・\n";
	$Mailbody .= "\n";
	$Mailbody .= "問題集 $Monsyunam の\n";
	$Mailbody .= "ご解答、ありがとうございます。\n";
	$Mailbody .= "\n";

	$Mailbody .= "問題と解答\n";
	$Mailbody .= "-------------------------------------------\n";


	$r=0;
	$ALLPoint=0;
	while ($r<$Maxrec)
	{
		$r++;
		$rr = substr($r+10000,1,4);
		#HTML上は、シーケンスとして名前付けされているが、値はQUESIDやSELIDである

		#シーケンス問題
		@Fields = ('SEQQ'.$rr);
		foreach (@Fields) {
		$QuesID = $in{$_};
		}

		#シーケンス選択肢
		@Fields = ('SEQS'.$rr);
		foreach (@Fields) {
		$SelID = $in{$_};
		}

		#データチェック
		#問題文を取得する
		$PistrMONSYUID = $MonsyuID;
		$PistrMAKMEMBID = $MakmembID;
		$PistrQUESID = $QuesID;
		SQL_CHK_2080_MONSYUIDMAKMEMBIDQUESID();

		#件数の獲得
		$reccount = $sth->rows;

		if ($reccount eq 0) {
			
			#問題が未登録
			$Questext = 'ERR';
			$KbnID = 'ERR';
		
		}
		else {
			#存在すれば、判定チェックする
			$ref = $sth->fetchrow_hashref();
			$Questext = $ref->{'QUESTEXT'};
			$KbnID = $ref->{'KBNID'};


			$Mailbody .= "■■■問題 $QuesID ■■■\n";
			$Mailbody .= "$Questext \n";
			$Mailbody .= "--------------------------- \n";

			#データチェック
			#選択肢文を取得する
			$PistrMONSYUID = $MonsyuID;
			$PistrMAKMEMBID = $MakmembID;
			$PistrQUESID = $QuesID;
			SQL_CHK_2090_MONSYUIDMAKMEMBIDQUESID();
			#件数の獲得
			$reccount = $sth->rows;
	
			if ($reccount eq 0) {
			
				#選択肢が未登録
				$Selext = 'ERR';
		
			}
			else {
				#選択肢を一覧表示
				while($ref = $sth->fetchrow_hashref()) {
					$SSelID = $ref->{'SELID'};
					$SSeltext = $ref->{'SELTEXT'};
					$Mailbody .= "選択肢 $SSelID: $SSeltext \n";
				}

				$Mailbody .= "--------------------------- \n";
			}


		}

		$PistrMONSYUID = $MonsyuID;
		$PistrMAKMEMBID = $MakmembID;
		$PistrQUESID = $QuesID;
		SQL_CHK_2010_MONSYUIDMAKMEMBIDQUESID();

		#件数の獲得
		$reccount = $sth->rows;
	
		if ($reccount eq 0) {
			
			#問題が未登録
			$UsrSelID = 'ERR';
			$AnsSelID = 'ERR';
			$Point = 0;
			$ALLPoint = $ALLPoint + $Point;
		
		}
		else {
			#存在すれば、判定チェックする
			$ref = $sth->fetchrow_hashref();
			$AnsSelID = $ref->{'SELID'};
			$AnsPoint = $ref->{'POINT'};
			$UsrSelID = $SelID;

			#データチェック
			#選択肢文を取得する（正解に対する）
			$PistrMONSYUID = $MonsyuID;
			$PistrMAKMEMBID = $MakmembID;
			$PistrQUESID = $QuesID;
			$PistrSELID = $AnsSelID;
			SQL_CHK_2090_MONSYUIDMAKMEMBIDQUESIDSELID();

			#件数の獲得
			$reccount = $sth->rows;
	
			if ($reccount eq 0) {
				#問題が未登録

				$InputErrMsg3="管理者にも警告を発行しました。";
				$InputErrMsg1 = "システムエラーが発生しました。";
				$InputErrMsg2 = "管理者にご確認お願いします。";
				DSP_INPUTERRMSG();

			}
			else {
				$ref = $sth->fetchrow_hashref();
				$AnsSeltext = $ref->{'SELTEXT'};

			}


			#データチェック
			#選択肢文を取得する（ユーザー解答に対する）
			$PistrMONSYUID = $MonsyuID;
			$PistrMAKMEMBID = $MakmembID;
			$PistrQUESID = $QuesID;
			$PistrSELID = $UsrSelID;
			SQL_CHK_2090_MONSYUIDMAKMEMBIDQUESIDSELID();

			#件数の獲得
			$reccount = $sth->rows;
	
			if ($reccount eq 0) {
				#問題が未登録
				$InputErrMsg3="管理者にも警告を発行しました。";
				$InputErrMsg1 = "システムエラーが発生しました。";
				$InputErrMsg2 = "管理者にご確認お願いします。";
				DSP_INPUTERRMSG();

			}
			else {
				$ref = $sth->fetchrow_hashref();
				$UsrSeltext = $ref->{'SELTEXT'};

			}

			$Mailbody .= " ●$Hname 様の回答： $UsrSelID  $UsrSeltext \n";
			$Mailbody .= " ◎正解は： $AnsSelID  $AnsSeltext \n";


			#判定
			if ($AnsSelID eq $UsrSelID ) {
				#正解
				$Mailbody .= "正解： $AnsPoint ﾎﾟｲﾝﾄ\n";
			}
			else {
				#誤り
				$Mailbody .= "誤り：0 ﾎﾟｲﾝﾄ \n";
				$AnsPoint = 0;
			}

			$Point = $AnsPoint;
			$ALLPoint = $ALLPoint + $Point;


		}

		$Mailbody .= "===========================================\n";


		SQL_INS_2040_USRANSLOG();

	}


	$Mailbody .= "===========================================\n";
	$Mailbody .= " $Hname 様の　合計ポイント   :$ALLPoint \n";
	$Mailbody .= "===========================================\n";
	$Mailbody .= " $Monsyunam の満点ポイント　：$MMAllpoint \n";
	$Mailbody .= " $Monsyunam の合格ポイント　：$Gokakupoint \n";
	$Mailbody .= "===========================================\n";
	
	if ($ALLPoint eq $MMAllpoint ) {
		$Mailbody .= "満点おめでとうございます。！！！\n";
		$Mailbody .= "経験値大幅ＵＰ。！！！\n";
	}
	elsif ($ALLPoint eq 0 ) {
		$Mailbody .= "残念です・・・\n";
		$Mailbody .= "\n";
	}
	else {
		$Subpoint = $MMAllpoint - $ALLPoint;
		$Mailbody .= "\n";
		$Mailbody .= "あと $Subpoint ポイント　で合格でした。\n";
		$Mailbody .= "\n";
	}

	$Mailbody .= "\n";
	$Mailbody .= "おつかれさまでした。\n";
	$Mailbody .= "\n";
	$Mailbody .= "--------------------------------------------\n";
	$Mailbody .= "$Vtext\n";

	$Mailbody .= "このメールは、「ツクル君のカルトクイズ！」へ今回参加された方に、\n";
	$Mailbody .= "配信されています。\n";
	$Mailbody .= "※参加していない場合は、配信対象となりません。\n";
	$Mailbody .= "\n";
	$Mailbody .= "最後までみてくれて、ありがとうございます。\n";
	$Mailbody .= "それでは、また。\n";
	$Mailbody .= "\n";
	$Mailbody .= "ツクル君「 $HITOROGOTOMsgnam2 」\n";
	$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";
	$Mailbody .= "発行元：バーチャルコネクション\n";
	$Mailbody .= "発行責任者：鶴丸\n";
	$Mailbody .= "編集スタッフ：まこりん と ツクル君ファミリー\n";
	$Mailbody .= "お問い合わせ: http://anetm.com/m/info.htm\n";
	$Mailbody .= "\n";
	$Mailbody .= "このメールは、アイネットマコトを利用して発行しています。\n";
	$Mailbody .= "お得なサービスがいっぱい！( http://anetm.com/m/ )\n";
	$Mailbody .= "・・・‥‥……━━━━━━━━━━━━━━━━━━━━━━━━━━━\n";

#	if ($Aflg eq 1){
#		$Mailbody .= "「$Hname様も、問題作ってみませんか？」\n";
#		$Mailbody .= "メンバー登録すれば、あなたも問題クリエータ！！\n";
#		$Mailbody .= "あなたの難問に、世界中の人が回答します。\n";
#		$Mailbody .= "\n";
#	}elsif ($Aflg eq 2) {
#		$Mailbody .= "「$Hname様も、問題作ってみませんか？」\n";
#		$Mailbody .= "せっかくメンバー登録しているのに、宝のもちぐされですよっ！！\n";
#		$Mailbody .= "今日から、あなたも問題クリエータ！！\n";
#		$Mailbody .= "あなたの難問に、世界中の人が回答します。\n";
#		$Mailbody .= "\n";
#	}


	##メール記録用
	$ISN_EMMAILOGMailbody=$Mailbody;

	&jcode'convert(*Mailbody, "jis");

	print MAIL "$Mailbody\n";
	close(MAIL);

}
1;
