#!/usr/local/bin/perl
##########################################
#  フォームから値を取得し変数にセットする  2000.03.25
#
#	引数 IN   フォームから送られてきたデータ(POST)
#	引数 OUT  一覧変数
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub RGM_SELECT {


	#ＡＮＭ関連ここから########################################
	if ($in{'SC'} eq 'DSP_RGMMAINMENU') {
	##ＡＮＭログイン後


		require "$PCMOJPATH/DSP/DSP_RGMMAINMENU.CGI";
		DSP_RGMMAINMENU();

	}elsif ($in{'SC'} eq 'DSP_RGMMAINMENU_NEW') {
	##ＡＮＭログイン後


		require "$PCMOJPATH/DSP/DSP_RGMMAINMENU_NEW.CGI";
		DSP_RGMMAINMENU_NEW();

	}elsif ($in{'SC'} eq 'R') {
	##ＡＮＭスピードくじここから


		require "$PCMOJPATH/DSP/R.CGI";
		R();

	}elsif ($in{'SC'} eq 'DSP_SPDATARI') {
	##ＡＮＭスピードくじここから

		require "$PCMOJPATH/DSP/DSP_SPDATARI.CGI";
		DSP_SPDATARI();



	#ＡＮＭサブルーチンコールのダブり関連ここから########################################
	}elsif ($in{'SC'} eq 'ACT_REFHTM') {
	##ＡＮＭサブルーチンコールのダブり


		require "$PCMOJPATH/DSP/ACT_REFHTM.CGI";
		ACT_REFHTM();

	}elsif ($in{'SC'} eq 'DSP_MEMBLOGINCHK') {
	##ＡＮＭログインここから


		require "$PCMOJPATH/DSP/DSP_MEMBLOGINCHK.CGI";
		DSP_MEMBLOGINCHK();

	}elsif ($in{'SC'} eq 'DSP_MEMBLOGINCHKA') {
	##ＡＮＭログインここから


		require "$PCMOJPATH/DSP/DSP_MEMBLOGINCHKA.CGI";
		DSP_MEMBLOGINCHKA();


	}elsif ($in{'SC'} eq 'IS') {
	##ＡＮＭログインここから


		require "$PCMOJPATH/DSP/IS.CGI";
		IS();

	}elsif ($in{'SC'} eq 'DSP_MEMBTRKKAKU') {
	##ＡＮＭ登録情報の変更・確認


		require "$PCMOJPATH/DSP/DSP_MEMBTRKKAKU.CGI";
		DSP_MEMBTRKKAKU();

	}elsif ($in{'SC'} eq 'NEWMB') {
	##ＯＰＴＩＮＤＥＸページ（メンバー登録画面　紹介によるもの）登録処理完了


		require "$PCMOJPATH/DSP/NEWMB.CGI";
		NEWMB();


	}elsif ($in{'SC'} eq 'DSP_NEWMEMBTRKOK') {
	##ＯＰＴＩＮＤＥＸページ（メンバー登録画面　紹介によるもの）登録処理完了


		require "$PCMOJPATH/DSP/DSP_NEWMEMBTRKOK.CGI";
		DSP_NEWMEMBTRKOK();

	}elsif ($in{'SC'} eq 'DSP_RWREGOK') {
	##ＯＰＴＩＮＤＥＸページ（メンバー登録画面　紹介によるもの）登録処理完了


		require "$PCMOJPATH/DSP/DSP_RWREGOK.CGI";
		DSP_RWREGOK();



	#ＯＰＴパスワード通知ここから########################################
	}elsif ($in{'SC'} eq 'DSP_BINGODM') {
	##ＯＰＴログインここから


		require "$PCMOJPATH/DSP/DSP_BINGODM.CGI";
		DSP_BINGODM();


	}elsif ($in{'SC'} eq 'DSP_BINGODMOK') {
	##ＯＰＴログインここから


		require "$PCMOJPATH/DSP/DSP_BINGODMOK.CGI";
		DSP_BINGODMOK();


	#ＯＰＴランキング関連ここから########################################
	}elsif ($in{'SC'} eq 'DSP_GPTOPRANK') {
	##ＯＰＴＧＰランキングトップ１００


		require "$PCMOJPATH/DSP/DSP_GPTOPRANK.CGI";
		DSP_GPTOPRANK();


	}elsif ($in{'SC'} eq 'DSP_GPWRSRANK') {
	##ＯＰＴＧＰランキングワースト１００


		require "$PCMOJPATH/DSP/DSP_GPWRSRANK.CGI";
		DSP_GPWRSRANK();


	}elsif ($in{'SC'} eq 'DSP_GPTOPRANK2') {
	##ＯＰＴＧＰランキングトップ１０００


		require "$PCMOJPATH/DSP/DSP_GPTOPRANK2.CGI";
		DSP_GPTOPRANK2();


	}elsif ($in{'SC'} eq 'DSP_GPWRSRANK2') {
	##ＯＰＴＧＰランキングワースト１０００


		require "$PCMOJPATH/DSP/DSP_GPWRSRANK2.CGI";
		DSP_GPWRSRANK2();



	}elsif ($in{'SC'} eq 'DSP_GPRANK') {
	##ＯＰＴＧＰランキング期間指定


		require "$PCMOJPATH/DSP/DSP_GPRANK.CGI";
		DSP_GPRANK();


	}elsif ($in{'SC'} eq 'DSP_GPRANKOKCHK') {
	##ＯＰＴＧＰランキング期間指定


		require "$PCMOJPATH/DSP/DSP_GPRANKOKCHK.CGI";
		DSP_GPRANKOKCHK();







	#ユーザー解約ここから########################################
	}elsif ($in{'SC'} eq 'DSP_MEMBKAIYAKU') {


		require "$PCMOJPATH/DSP/DSP_MEMBKAIYAKU.CGI";
		DSP_MEMBKAIYAKU();

	}elsif ($in{'SC'} eq 'DSP_MEMBKAIYAKUOK') {


		require "$PCMOJPATH/DSP/DSP_MEMBKAIYAKUOK.CGI";
		DSP_MEMBKAIYAKUOK();





	}elsif ($in{'SC'} eq 'DSP_USERMAIL') {
	##メール受信閲覧リスト


		require "$PCMOJPATH/DSP/DSP_USERMAIL.CGI";
		DSP_USERMAIL();

	}elsif ($in{'SC'} eq 'DSP_USERMAILB') {
	##メール受信閲覧リスト(本文）


		require "$PCMOJPATH/DSP/DSP_USERMAILB.CGI";
		DSP_USERMAILB();









	#ＡＮＭ登録情報の変更・確認ここから########################################
	}elsif ($in{'SC'} eq 'DSP_MEMBTRKUPD') {
	##ＡＮＭ登録情報の変更・確認


		require "$PCMOJPATH/DSP/DSP_MEMBTRKUPD.CGI";
		DSP_MEMBTRKUPD();

	}elsif ($in{'SC'} eq 'DSP_MEMBTRKUPDKAKU') {
	##ＡＮＭ登録情報の変更・確認


		require "$PCMOJPATH/DSP/DSP_MEMBTRKUPDKAKU.CGI";
		DSP_MEMBTRKUPDKAKU();


	}elsif ($in{'SC'} eq 'DSP_MEMBTRKUPDOK') {
	##ＡＮＭ登録情報の変更・確認


		require "$PCMOJPATH/DSP/DSP_MEMBTRKUPDOK.CGI";
		DSP_MEMBTRKUPDOK();



	}elsif ($in{'SC'} eq 'DSP_MEMBSYOHIN') {
	##ＡＮＭ登録情報の変更・確認


		require "$PCMOJPATH/DSP/DSP_MEMBSYOHIN.CGI";
		DSP_MEMBSYOHIN();

	}elsif ($in{'SC'} eq 'DSP_MEMBSYOHINDTL') {
	##ＡＮＭ登録情報の変更・確認


		require "$PCMOJPATH/DSP/DSP_MEMBSYOHINDTL.CGI";
		DSP_MEMBSYOHINDTL();

	}elsif ($in{'SC'} eq 'DSP_MEMBSYOHINKAKU') {
	##ＡＮＭ登録情報の変更・確認


		require "$PCMOJPATH/DSP/DSP_MEMBSYOHINKAKU.CGI";
		DSP_MEMBSYOHINKAKU();


	}elsif ($in{'SC'} eq 'DSP_MEMBSYOHINOK') {
	##ＡＮＭ登録情報の変更・確認


		require "$PCMOJPATH/DSP/DSP_MEMBSYOHINOK.CGI";
		DSP_MEMBSYOHINOK();


	#ＡＮＭパスワード通知ここから########################################
	}elsif ($in{'SC'} eq 'DSP_RETPASSOK') {
	##ＡＮＭログインここから


		require "$PCMOJPATH/DSP/DSP_RETPASSOK.CGI";
		DSP_RETPASSOK();




	#ＡＮＭツクル君のメールでビンゴ登録ここから########################################
	}elsif ($in{'SC'} eq 'DSP_BINGOROOM') {
	##ＡＮＭツクル君のメールでビンゴルーム

		require "$PCMOJPATH/DSP/DSP_BINGOROOM.CGI";
		DSP_BINGOROOM();


	}elsif ($in{'SC'} eq 'DSP_BINGOROOM2') {
	##ＡＮＭツクル君のメールでビンゴルーム

		require "$PCMOJPATH/DSP/DSP_BINGOROOM2.CGI";
		DSP_BINGOROOM2();

	}elsif ($in{'SC'} eq 'DSP_BINGO') {
	##ＡＮＭツクル君のメールでビンゴルーム

		require "$PCMOJPATH/DSP/DSP_BINGO.CGI";
		DSP_BINGO();

	}elsif ($in{'SC'} eq 'BG') {
	##ＡＮＭツクル君のメールでビンゴルーム（ツクル君のメールでビンゴ結果ハイライト）
	##レース結果をメールでお知らせします。
	

		require "$PCMOJPATH/DSP/BG.CGI";
		BG();



	}elsif ($in{'SC'} eq 'DSP_MGZDM') {
	##ＡＮＭスピードくじここから

		require "$PCMOJPATH/DSP/DSP_MGZDM.CGI";
		DSP_MGZDM();


	}elsif ($in{'SC'} eq 'DSP_MGZDMOK') {
	##ＡＮＭスピードくじここから

		require "$PCMOJPATH/DSP/DSP_MGZDMOK.CGI";
		DSP_MGZDMOK();

	#ＡＮＭ宛名不明解除ここから########################################
	}elsif ($in{'SC'} eq 'DSP_MEMBTRKNGSCLS') {
	##ＡＮＭ宛名不明解除

		require "$PCMOJPATH/DSP/DSP_MEMBTRKNGSCLS.CGI";
		DSP_MEMBTRKNGSCLS();




	#ＡＮＭ管理ここから########################################
	}elsif ($in{'SC'} eq 'DSP_MGZEMAIL') {
	##ＡＮＭメールマガジン購読・解除


		require "$PCMOJPATH/DSP/DSP_MGZEMAIL.CGI";
		DSP_MGZEMAIL();


	#ＡＮＭ管理ここから########################################
	}elsif ($in{'SC'} eq 'DSP_MEMBKENSAK') {
	##ＡＮＭユーザー検索


		require "$PCMOJPATH/DSP/DSP_MEMBKENSAK.CGI";
		DSP_MEMBKENSAK();

	}elsif ($in{'SC'} eq 'DSP_MEMBKENSAKOK') {
	##ＡＮＭユーザー検索


		require "$PCMOJPATH/DSP/DSP_MEMBKENSAKOK.CGI";
		DSP_MEMBKENSAKOK();



##i-mode

	}elsif ($in{'SC'} eq 'ISD_MEMBLOGINCHK') {

		require "$PCMOJPATH/DSP/ISD_MEMBLOGINCHK.CGI";
		ISD_MEMBLOGINCHK();


	}elsif ($in{'SC'} eq 'ISD_RGMMAINMENU') {

		require "$PCMOJPATH/DSP/ISD_RGMMAINMENU.CGI";
		ISD_RGMMAINMENU();

	}elsif ($in{'SC'} eq 'ISD_MEMBKAIYAKU') {

		require "$PCMOJPATH/DSP/ISD_MEMBKAIYAKU.CGI";
		ISD_MEMBKAIYAKU();

	}elsif ($in{'SC'} eq 'ISD_MEMBKAIYAKUOK') {

		require "$PCMOJPATH/DSP/ISD_MEMBKAIYAKUOK.CGI";
		ISD_MEMBKAIYAKUOK();

	}elsif ($in{'SC'} eq 'ISD_MEMBTRKUPD') {

		require "$PCMOJPATH/DSP/ISD_MEMBTRKUPD.CGI";
		ISD_MEMBTRKUPD();

	}elsif ($in{'SC'} eq 'ISD_MEMBTRKUPDOK') {

		require "$PCMOJPATH/DSP/ISD_MEMBTRKUPDOK.CGI";
		ISD_MEMBTRKUPDOK();

	}elsif ($in{'SC'} eq 'ISD_NEWMEMBTRKOK') {

		require "$PCMOJPATH/DSP/ISD_NEWMEMBTRKOK.CGI";
		ISD_NEWMEMBTRKOK();


	}elsif ($in{'SC'} eq 'ML') {

		require "$PCMOJPATH/DSP/ML.CGI";
		ML();


	}elsif ($in{'SC'} eq 'ISD_BINGOROOM') {

		require "$PCMOJPATH/DSP/ISD_BINGOROOM.CGI";
		ISD_BINGOROOM();

	}elsif ($in{'SC'} eq 'ISD_BINGO') {

		require "$PCMOJPATH/DSP/ISD_BINGO.CGI";
		ISD_BINGO();

	}elsif ($in{'SC'} eq 'ISD_BINGOROOM2') {

		require "$PCMOJPATH/DSP/ISD_BINGOROOM2.CGI";
		ISD_BINGOROOM2();


	}elsif ($in{'SC'} eq 'ISD_GPRANKOK') {

		require "$PCMOJPATH/DSP/ISD_GPRANKOK.CGI";
		ISD_GPRANKOK();

	}elsif ($in{'SC'} eq 'ISD_SYOKAI') {
	##クイズ


		require "$PCMOJPATH/DSP/ISD_SYOKAI.CGI";
		ISD_SYOKAI();


	}elsif ($in{'SC'} eq 'ISD_SYOKAIOK') {
	##クイズ


		require "$PCMOJPATH/DSP/ISD_SYOKAIOK.CGI";
		ISD_SYOKAIOK();


	}elsif ($in{'SC'} eq 'ER') {
		require "$PCMOJPATH/DSP/ER.CGI";
		ER();



	#問い合わせここから########################################
	}elsif ($in{'SC'} eq 'DSP_TOIAWASEOK') {
	##問い合わせ

		require "$PCMOJPATH/DSP/DSP_TOIAWASEOK.CGI";
		DSP_TOIAWASEOK();

	}elsif ($in{'SC'} eq 'DSP_ISDYUDOOK') {
	##問い合わせ

		require "$PCMOJPATH/DSP/DSP_ISDYUDOOK.CGI";
		DSP_ISDYUDOOK();

	}elsif ($in{'SC'} eq 'DSP_SYMEMBROOM') {
	##ＡＮＭ紹介ルーム

		require "$PCMOJPATH/DSP/DSP_SYMEMBROOM.CGI";
		DSP_SYMEMBROOM();


	}elsif ($in{'SC'} eq 'DSP_SYSMF') {
	##ＯＰＴ宛名不明メールアドレスデータインポート処理


		require "$PCMOJPATH/DSP/DSP_SYSMF.CGI";
		DSP_SYSMF();

	}elsif ($in{'SC'} eq 'DSP_SYSFREEMF') {
	##ＯＰＴ宛名不明メールアドレスデータインポート処理


		require "$PCMOJPATH/DSP/DSP_SYSFREEMF.CGI";
		DSP_SYSFREEMF();








	#メールマガジン登録ここから########################################
	}elsif ($in{'SC'} eq 'DSP_MGZTRK') {
	##メールマガジン登録または変更


		require "$PCMOJPATH/DSP/DSP_MGZTRK.CGI";
		DSP_MGZTRK();


	}elsif ($in{'SC'} eq 'DSP_MGZTRKKAKU') {
	##メールマガジン登録または変更確認


		require "$PCMOJPATH/DSP/DSP_MGZTRKKAKU.CGI";
		DSP_MGZTRKKAKU();


	}elsif ($in{'SC'} eq 'DSP_MGZTRKOK') {
	##メールマガジン登録または変更完了


		require "$PCMOJPATH/DSP/DSP_MGZTRKOK.CGI";
		DSP_MGZTRKOK();


	}elsif ($in{'SC'} eq 'DSP_MGZLIST') {
	##メールマガジン登録または変更完了


		require "$PCMOJPATH/DSP/DSP_MGZLIST.CGI";
		DSP_MGZLIST();


	}elsif ($in{'SC'} eq 'DSP_MGZDMTRKLIST') {
	##メールマガジン配信予約登録

		require "$PCMOJPATH/DSP/DSP_MGZDMTRKLIST.CGI";
		DSP_MGZDMTRKLIST();

	}elsif ($in{'SC'} eq 'DSP_MGZDMTRK') {
	##メールマガジン配信予約登録

		require "$PCMOJPATH/DSP/DSP_MGZDMTRK.CGI";
		DSP_MGZDMTRK();

	}elsif ($in{'SC'} eq 'DSP_MGZDMTRKKAKU') {
	##メールマガジン配信予約登録確認

		require "$PCMOJPATH/DSP/DSP_MGZDMTRKKAKU.CGI";
		DSP_MGZDMTRKKAKU();


	}elsif ($in{'SC'} eq 'DSP_MGZDMTRKOK') {
	##メールマガジン配信予約登録完了

		require "$PCMOJPATH/DSP/DSP_MGZDMTRKOK.CGI";
		DSP_MGZDMTRKOK();

	}elsif ($in{'SC'} eq 'DSP_MGZDMTRKDELOK') {
	##メールマガジン配信予約登録完了

		require "$PCMOJPATH/DSP/DSP_MGZDMTRKDELOK.CGI";
		DSP_MGZDMTRKDELOK();


	}elsif ($in{'SC'} eq 'DSP_MEMBINFO') {
	##問い合わせツール


		require "$PCMOJPATH/DSP/DSP_MEMBINFO.CGI";
		DSP_MEMBINFO();

	}elsif ($in{'SC'} eq 'DSP_MEMBINFOOK') {
	##問い合わせツール


		require "$PCMOJPATH/DSP/DSP_MEMBINFOOK.CGI";
		DSP_MEMBINFOOK();


	#メール一斉発信ここから########################################
	}elsif ($in{'SC'} eq 'DSP_MAILHASSIN') {
	#メール登録画面表示


		require "$PCMOJPATH/DSP/DSP_MAILHASSIN.CGI";
		DSP_MAILHASSIN();


	}elsif ($in{'SC'} eq 'DSP_MAILHASSINOK') {
	#メール発信結果画面表示


		require "$PCMOJPATH/DSP/DSP_MAILHASSINOK.CGI";
		DSP_MAILHASSINOK();

	}elsif ($in{'SC'} eq 'DSP_MAILHASSINOLDOK') {
	#メール発信結果画面表示


		require "$PCMOJPATH/DSP/DSP_MAILHASSINOLDOK.CGI";
		DSP_MAILHASSINOLDOK();

	#メール一斉発信ここから########################################
	}elsif ($in{'SC'} eq 'DSP_MGZMAILHASSIN') {
	#メール登録画面表示


		require "$PCMOJPATH/DSP/DSP_MGZMAILHASSIN.CGI";
		DSP_MGZMAILHASSIN();


	}elsif ($in{'SC'} eq 'DSP_MGZMAILHASSINOK') {
	#メール発信結果画面表示


		require "$PCMOJPATH/DSP/DSP_MGZMAILHASSINOK.CGI";
		DSP_MGZMAILHASSINOK();




	#スピードくじメール一斉発信ここから########################################
	}elsif ($in{'SC'} eq 'DSP_SPDMAILHASSIN') {
	#メール登録画面表示


		require "$PCMOJPATH/DSP/DSP_SPDMAILHASSIN.CGI";
		DSP_SPDMAILHASSIN();


	}elsif ($in{'SC'} eq 'DSP_SPDMAILHASSINOK') {
	#メール発信結果画面表示


		require "$PCMOJPATH/DSP/DSP_SPDMAILHASSINOK.CGI";
		DSP_SPDMAILHASSINOK();



	}elsif ($in{'SC'} eq 'BAT_NEWMEMBTRKOK') {
	##ＯＰＴＩＮＤＥＸページ（メンバー登録画面　紹介によるもの）登録処理完了


		require "$PCMOJPATH/DSP/BAT_NEWMEMBTRKOK.CGI";
		BAT_NEWMEMBTRKOK();



	#ＡＮＭメンテナンスここから########################################
	}elsif ($in{'SC'} eq 'DSP_SYOHINHASSOLIST') {
	##ＡＮＭオーダーステータス項目登録

		require "$PCMOJPATH/DSP/DSP_SYOHINHASSOLIST.CGI";
		DSP_SYOHINHASSOLIST();

	}elsif ($in{'SC'} eq 'DSP_SYOHINHASSOLISTKAKU') {
	##ＡＮＭオーダーステータス項目登録

		require "$PCMOJPATH/DSP/DSP_SYOHINHASSOLISTKAKU.CGI";
		DSP_SYOHINHASSOLISTKAKU();

	}elsif ($in{'SC'} eq 'DSP_SYOHINHASSOLISTOK') {
	##ＡＮＭオーダーステータス項目登録

		require "$PCMOJPATH/DSP/DSP_SYOHINHASSOLISTOK.CGI";
		DSP_SYOHINHASSOLISTOK();

	}elsif ($in{'SC'} eq 'DSP_SYOHINHASSOLISTTEXT') {
	##ＡＮＭオーダーステータス項目登録

		require "$PCMOJPATH/DSP/DSP_SYOHINHASSOLISTTEXT.CGI";
		DSP_SYOHINHASSOLISTTEXT();


	#ＡＮＭ広告管理ここから########################################
	}elsif ($in{'SC'} eq 'DSP_ADDADCONTENT') {
	##ＡＮＭ広告項目登録


		require "$PCMOJPATH/DSP/DSP_ADDADCONTENT.CGI";
		DSP_ADDADCONTENT();


	}elsif ($in{'SC'} eq 'DSP_ADDADCONTENTOK') {
	##ＡＮＭ広告項目登録処理


		require "$PCMOJPATH/DSP/DSP_ADDADCONTENTOK.CGI";
		DSP_ADDADCONTENTOK();




	#該当なしシステムエラーここから########################################
	}else{
		print "Content-type: text/html\n\n";
		print "<HTML>\n";
		print "<HEAD>\n";
		print "<TITLE>エラー</TITLE>\n";
		print "</HEAD>\n";
		print "<body text=#FFFFFF >\n";
		print "システムエラー発生！！\n";
		print "</body>\n";
		print "</HTML>\n";


	}


}
1;
