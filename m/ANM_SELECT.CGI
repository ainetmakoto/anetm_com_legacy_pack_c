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
sub ANM_SELECT {


	#ＡＮＭ関連ここから########################################
	if ($in{'SC'} eq 'DSP_ANMMAINMENU') {
	##ＡＮＭログイン後


		require "$PCMOJPATH/DSP/DSP_ANMMAINMENU.CGI";
		DSP_ANMMAINMENU();

	}elsif ($in{'SC'} eq 'DSP_ANMMAINMENU_NEW') {
	##ＡＮＭスピードくじここから


		require "$PCMOJPATH/DSP/DSP_ANMMAINMENU_NEW.CGI";
		DSP_ANMMAINMENU_NEW();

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

	}elsif ($in{'SC'} eq 'DSP_MEMBLOGINCHK_NEW') {
	##ＡＮＭログインここから


		require "$PCMOJPATH/DSP/DSP_MEMBLOGINCHK_NEW.CGI";
		DSP_MEMBLOGINCHK_NEW();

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
	}elsif ($in{'SC'} eq 'DSP_RETPASS') {
	##ＯＰＴログインここから


		require "$PCMOJPATH/DSP/DSP_RETPASS.CGI";
		DSP_RETPASS();


	}elsif ($in{'SC'} eq 'DSP_RETPASSOK') {
	##ＯＰＴログインここから


		require "$PCMOJPATH/DSP/DSP_RETPASSOK.CGI";
		DSP_RETPASSOK();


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



	#ＡＮＭメールフレンド登録ここから########################################
	}elsif ($in{'SC'} eq 'DSP_MFMEMBTRKROOM') {
	##ＡＮＭメールフレンドルーム

		require "$PCMOJPATH/DSP/DSP_MFMEMBTRKROOM.CGI";
		DSP_MFMEMBTRKROOM();


	}elsif ($in{'SC'} eq 'DSP_MFMEMBKENSAKROOM') {
	##ＡＮＭメールフレンド検索ローム

		require "$PCMOJPATH/DSP/DSP_MFMEMBKENSAKROOM.CGI";
		DSP_MFMEMBKENSAKROOM();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBKENSAKADAT') {
	##ＡＮＭメールフレンド検索趣味の条件

		require "$PCMOJPATH/DSP/DSP_MFMEMBKENSAKADAT.CGI";
		DSP_MFMEMBKENSAKADAT();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBKENSAKADRKEN') {
	##ＡＮＭメールフレンド検索地域の条件

		require "$PCMOJPATH/DSP/DSP_MFMEMBKENSAKADRKEN.CGI";
		DSP_MFMEMBKENSAKADRKEN();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBKENSAKNENDAI') {
	##ＡＮＭメールフレンド検索年代の条件

		require "$PCMOJPATH/DSP/DSP_MFMEMBKENSAKNENDAI.CGI";
		DSP_MFMEMBKENSAKNENDAI();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBKENSAKKOSEI') {
	##ＡＮＭメールフレンド検索性格の条件

		require "$PCMOJPATH/DSP/DSP_MFMEMBKENSAKKOSEI.CGI";
		DSP_MFMEMBKENSAKKOSEI();


	}elsif ($in{'SC'} eq 'DSP_MFMEMBKENSAKALL') {
	##ＡＮＭメールフレンド条件なし新着順

		require "$PCMOJPATH/DSP/DSP_MFMEMBKENSAKALL.CGI";
		DSP_MFMEMBKENSAKALL();


	}elsif ($in{'SC'} eq 'DSP_MFMEMBKENSAK') {
	##ＡＮＭメールフレンド検索複雑な条件

		require "$PCMOJPATH/DSP/DSP_MFMEMBKENSAK.CGI";
		DSP_MFMEMBKENSAK();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBKENSAKOK') {
	##ＡＮＭメールフレンド検索結果

		require "$PCMOJPATH/DSP/DSP_MFMEMBKENSAKOK.CGI";
		DSP_MFMEMBKENSAKOK();


	}elsif ($in{'SC'} eq 'DSP_MFMEMBTRK') {
	##ＡＮＭメールフレンド登録

		require "$PCMOJPATH/DSP/DSP_MFMEMBTRK.CGI";
		DSP_MFMEMBTRK();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBTRKKAKU') {
	##ＡＮＭメールフレンド登録

		require "$PCMOJPATH/DSP/DSP_MFMEMBTRKKAKU.CGI";
		DSP_MFMEMBTRKKAKU();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBTRKOK') {
	##ＡＮＭメールフレンド登録

		require "$PCMOJPATH/DSP/DSP_MFMEMBTRKOK.CGI";
		DSP_MFMEMBTRKOK();



	}elsif ($in{'SC'} eq 'DSP_MFMEMBTRKDTL') {
	##ＡＮＭメールフレンド詳細情報

		require "$PCMOJPATH/DSP/DSP_MFMEMBTRKDTL.CGI";
		DSP_MFMEMBTRKDTL();


	}elsif ($in{'SC'} eq 'DSP_MFMEMBEMAIL') {
	##ＡＮＭメールフレンドメール交換

		require "$PCMOJPATH/DSP/DSP_MFMEMBEMAIL.CGI";
		DSP_MFMEMBEMAIL();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBEMAILKAKU') {
	##ＡＮＭメールフレンドメール交換確認

		require "$PCMOJPATH/DSP/DSP_MFMEMBEMAILKAKU.CGI";
		DSP_MFMEMBEMAILKAKU();


	}elsif ($in{'SC'} eq 'DSP_MFMEMBEMAILOK') {
	##ＡＮＭメールフレンドメール交換メール送信

		require "$PCMOJPATH/DSP/DSP_MFMEMBEMAILOK.CGI";
		DSP_MFMEMBEMAILOK();





	}elsif ($in{'SC'} eq 'DSP_MFMEMBISDEMAIL') {
	##ＡＮＭメールフレンドメール交換

		require "$PCMOJPATH/DSP/DSP_MFMEMBISDEMAIL.CGI";
		DSP_MFMEMBISDEMAIL();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBISDEMAILKAKU') {
	##ＡＮＭメールフレンドメール交換確認

		require "$PCMOJPATH/DSP/DSP_MFMEMBISDEMAILKAKU.CGI";
		DSP_MFMEMBISDEMAILKAKU();


	}elsif ($in{'SC'} eq 'DSP_MFMEMBISDEMAILOK') {
	##ＡＮＭメールフレンドメール交換メール送信

		require "$PCMOJPATH/DSP/DSP_MFMEMBISDEMAILOK.CGI";
		DSP_MFMEMBISDEMAILOK();




	}elsif ($in{'SC'} eq 'DSP_MFMEMBTRKDEL') {
	##ＡＮＭメールフレンドを拒否する

		require "$PCMOJPATH/DSP/DSP_MFMEMBTRKDEL.CGI";
		DSP_MFMEMBTRKDEL();

#	}elsif ($in{'SC'} eq 'DSP_MFMEMBTRKDELKAKU') {
#	##ＡＮＭメールフレンドを拒否する確認
#
#		require "$PCMOJPATH/DSP/DSP_MFMEMBTRKDELKAKU.CGI";
#		DSP_MFMEMBTRKDELKAKU();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBTRKDELOK') {
	##ＡＮＭメールフレンドを拒否確定

		require "$PCMOJPATH/DSP/DSP_MFMEMBTRKDELOK.CGI";
		DSP_MFMEMBTRKDELOK();



	}elsif ($in{'SC'} eq 'DSP_MFMEMBTRKFROMDEL') {
	##ＡＮＭメールフレンドを拒否する

		require "$PCMOJPATH/DSP/DSP_MFMEMBTRKFROMDEL.CGI";
		DSP_MFMEMBTRKFROMDEL();

#	}elsif ($in{'SC'} eq 'DSP_MFMEMBTRKFROMDELKAKU') {
#	##ＡＮＭメールフレンドを拒否する確認
#
#		require "$PCMOJPATH/DSP/DSP_MFMEMBTRKFROMDELKAKU.CGI";
#		DSP_MFMEMBTRKFROMDELKAKU();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBTRKFROMDELOK') {
	##ＡＮＭメールフレンドを拒否確定

		require "$PCMOJPATH/DSP/DSP_MFMEMBTRKFROMDELOK.CGI";
		DSP_MFMEMBTRKFROMDELOK();



	}elsif ($in{'SC'} eq 'DSP_MFMEMBTRKFROMKENDEL') {
	##ＡＮＭメールフレンドを拒否する

		require "$PCMOJPATH/DSP/DSP_MFMEMBTRKFROMKENDEL.CGI";
		DSP_MFMEMBTRKFROMKENDEL();

#	}elsif ($in{'SC'} eq 'DSP_MFMEMBTRKFROMKENDELKAKU') {
#	##ＡＮＭメールフレンドを拒否する確認
#
#		require "$PCMOJPATH/DSP/DSP_MFMEMBTRKFROMKENDELKAKU.CGI";
#		DSP_MFMEMBTRKFROMKENDELKAKU();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBTRKFROMKENDELOK') {
	##ＡＮＭメールフレンドを拒否確定

		require "$PCMOJPATH/DSP/DSP_MFMEMBTRKFROMKENDELOK.CGI";
		DSP_MFMEMBTRKFROMKENDELOK();



	}elsif ($in{'SC'} eq 'DSP_MFMEMBTOEMAIL') {
	##ＡＮＭメールフレンドメール交換返信

		require "$PCMOJPATH/DSP/DSP_MFMEMBTOEMAIL.CGI";
		DSP_MFMEMBTOEMAIL();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBTOEMAILKAKU') {
	##ＡＮＭメールフレンドメール交換返信確認

		require "$PCMOJPATH/DSP/DSP_MFMEMBTOEMAILKAKU.CGI";
		DSP_MFMEMBTOEMAILKAKU();


	}elsif ($in{'SC'} eq 'DSP_MFMEMBTOEMAILOK') {
	##ＡＮＭメールフレンドメール交換メール送信（返信）

		require "$PCMOJPATH/DSP/DSP_MFMEMBTOEMAILOK.CGI";
		DSP_MFMEMBTOEMAILOK();



	}elsif ($in{'SC'} eq 'DSP_MFMEMBTOISDEMAIL') {
	##ＡＮＭメールフレンドメール交換返信

		require "$PCMOJPATH/DSP/DSP_MFMEMBTOISDEMAIL.CGI";
		DSP_MFMEMBTOISDEMAIL();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBTOISDEMAILKAKU') {
	##ＡＮＭメールフレンドメール交換返信確認

		require "$PCMOJPATH/DSP/DSP_MFMEMBTOISDEMAILKAKU.CGI";
		DSP_MFMEMBTOISDEMAILKAKU();


	}elsif ($in{'SC'} eq 'DSP_MFMEMBTOISDEMAILOK') {
	##ＡＮＭメールフレンドメール交換メール送信（返信）

		require "$PCMOJPATH/DSP/DSP_MFMEMBTOISDEMAILOK.CGI";
		DSP_MFMEMBTOISDEMAILOK();




	}elsif ($in{'SC'} eq 'DSP_MFMEMBNGEMAIL') {
	##ＡＮＭメールフレンドルール違反通知

		require "$PCMOJPATH/DSP/DSP_MFMEMBNGEMAIL.CGI";
		DSP_MFMEMBNGEMAIL();

	}elsif ($in{'SC'} eq 'DSP_MFMEMBNGEMAILKAKU') {
	##ＡＮＭメールフレンドルール違反通知確認

		require "$PCMOJPATH/DSP/DSP_MFMEMBNGEMAILKAKU.CGI";
		DSP_MFMEMBNGEMAILKAKU();


	}elsif ($in{'SC'} eq 'DSP_MFMEMBNGEMAILOK') {
	##ＡＮＭメールフレンドルール違反通知送信（返信）

		require "$PCMOJPATH/DSP/DSP_MFMEMBNGEMAILOK.CGI";
		DSP_MFMEMBNGEMAILOK();




	}elsif ($in{'SC'} eq 'TET') {
	##ＡＮＭメールフレンドメールジャンプ

		require "$PCMOJPATH/DSP/TET.CGI";
		TET();

	}elsif ($in{'SC'} eq 'TED') {
	##ＡＮＭメールフレンドメールジャンプ

		require "$PCMOJPATH/DSP/TED.CGI";
		TED();


##ＡＮＭメールフレンド登録
##ここまで



##ＡＮＭデベロッパーツール登録
##ここから

	}elsif ($in{'SC'} eq 'DSP_DTMEMBKENSAK') {
	##ＡＮＭデベロッパーツール検索複雑な条件

		require "$PCMOJPATH/DSP/DSP_DTMEMBKENSAK.CGI";
		DSP_DTMEMBKENSAK();

	}elsif ($in{'SC'} eq 'DSP_DTMEMBKENSAKOK') {
	##ＡＮＭデベロッパーツール検索結果

		require "$PCMOJPATH/DSP/DSP_DTMEMBKENSAKOK.CGI";
		DSP_DTMEMBKENSAKOK();


	}elsif ($in{'SC'} eq 'DSP_DTMEMBTRK') {
	##ＡＮＭデベロッパーツール登録

		require "$PCMOJPATH/DSP/DSP_DTMEMBTRK.CGI";
		DSP_DTMEMBTRK();

	}elsif ($in{'SC'} eq 'DSP_DTMEMBTRKKAKU') {
	##ＡＮＭデベロッパーツール登録

		require "$PCMOJPATH/DSP/DSP_DTMEMBTRKKAKU.CGI";
		DSP_DTMEMBTRKKAKU();

	}elsif ($in{'SC'} eq 'DSP_DTMEMBTRKOK') {
	##ＡＮＭデベロッパーツール登録

		require "$PCMOJPATH/DSP/DSP_DTMEMBTRKOK.CGI";
		DSP_DTMEMBTRKOK();



	}elsif ($in{'SC'} eq 'DSP_DTMEMBTRKDTL') {
	##ＡＮＭデベロッパーツール詳細情報

		require "$PCMOJPATH/DSP/DSP_DTMEMBTRKDTL.CGI";
		DSP_DTMEMBTRKDTL();

	}elsif ($in{'SC'} eq 'DTDTL') {
	##ＡＮＭデベロッパーツール詳細情報

		require "$PCMOJPATH/DSP/DTDTL.CGI";
		DTDTL();


##ＡＮＭデベロッパーツール登録
##ここまで



	#ユーザー解約ここから########################################
	}elsif ($in{'SC'} eq 'DSP_MEMBKAIYAKU') {


		require "$PCMOJPATH/DSP/DSP_MEMBKAIYAKU.CGI";
		DSP_MEMBKAIYAKU();

	}elsif ($in{'SC'} eq 'DSP_MEMBKAIYAKUOK') {


		require "$PCMOJPATH/DSP/DSP_MEMBKAIYAKUOK.CGI";
		DSP_MEMBKAIYAKUOK();








	}elsif ($in{'SC'} eq 'DSP_CLKMGZMSGTRK') {
	##めるＣＯＭメンバーメールマガジン配信メッセージ登録

		require "$PCMOJPATH/DSP/DSP_CLKMGZMSGTRK.CGI";
		DSP_CLKMGZMSGTRK();

	}elsif ($in{'SC'} eq 'DSP_CLKMGZMSGTRKKAKU') {
	##めるＣＯＭメンバーメールマガジン配信メッセージ登録確認

		require "$PCMOJPATH/DSP/DSP_CLKMGZMSGTRKKAKU.CGI";
		DSP_CLKMGZMSGTRKKAKU();


	}elsif ($in{'SC'} eq 'DSP_CLKMGZMSGTRKOK') {
	##めるＣＯＭメンバーメールマガジン配信メッセージ登録完了

		require "$PCMOJPATH/DSP/DSP_CLKMGZMSGTRKOK.CGI";
		DSP_CLKMGZMSGTRKOK();





#	#ＡＮＭサブルーチンコールのダブり関連ここから########################################
#	}elsif ($in{'SC'} eq 'DSP_ANMADMINMAINMENU') {
#	##ＡＮＭログイン後
#
#
#		require "$PCMOJPATH/DSP/DSP_ANMADMINMAINMENU.CGI";
#		DSP_ANMADMINMAINMENU();
#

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
	}elsif ($in{'SC'} eq 'DSP_RETPASS') {
	##ＡＮＭログインここから


		require "$PCMOJPATH/DSP/DSP_RETPASS.CGI";
		DSP_RETPASS();


	}elsif ($in{'SC'} eq 'DSP_RETPASSOK') {
	##ＡＮＭログインここから


		require "$PCMOJPATH/DSP/DSP_RETPASSOK.CGI";
		DSP_RETPASSOK();


	#ツクル君の独り言関連ここから########################################
	}elsif ($in{'SC'} eq 'DSP_HITORIGOTOROOM') {
	##ツクル君の独り言


		require "$PCMOJPATH/DSP/DSP_HITORIGOTOROOM.CGI";
		DSP_HITORIGOTOROOM();


	}elsif ($in{'SC'} eq 'DSP_MGZMEMBTRKKAKU') {
	##ツクル君の独り言メールマガジンページ購読

		require "$PCMOJPATH/DSP/DSP_MGZMEMBTRKKAKU.CGI";
		DSP_MGZMEMBTRKKAKU();

	}elsif ($in{'SC'} eq 'DSP_MGZMEMBTRKUPDOK') {
	##ツクル君の独り言メールマガジンページ購読

		require "$PCMOJPATH/DSP/DSP_MGZMEMBTRKUPDOK.CGI";
		DSP_MGZMEMBTRKUPDOK();

	#ＶＮＱ関連ここから########################################
	}elsif ($in{'SC'} eq 'DSP_WEBSELKEN') {
	##クイズ


		require "$PCMOJPATH/DSP/DSP_WEBSELKEN.CGI";
		DSP_WEBSELKEN();


	}elsif ($in{'SC'} eq 'DSP_WEBSELWRT') {
	##クイズ


		require "$PCMOJPATH/DSP/DSP_WEBSELWRT.CGI";
		DSP_WEBSELWRT();

	}elsif ($in{'SC'} eq 'DSP_WEBSELANS') {
	##クイズ


		require "$PCMOJPATH/DSP/DSP_WEBSELANS.CGI";
		DSP_WEBSELANS();





	#ＡＮＭギャンブル大帝登録ここから########################################
	}elsif ($in{'SC'} eq 'DSP_GYANROOM') {
	##ＡＮＭギャンブル大帝ルーム

		require "$PCMOJPATH/DSP/DSP_GYANROOM.CGI";
		DSP_GYANROOM();


	}elsif ($in{'SC'} eq 'DSP_GYANMONST') {
	##ＡＮＭギャンブル大帝ルーム（モンスターハウス）

		require "$PCMOJPATH/DSP/DSP_GYANMONST.CGI";
		DSP_GYANMONST();


	}elsif ($in{'SC'} eq 'DSP_GYANKEIBA') {
	##ＡＮＭギャンブル大帝ルーム（競馬伝）

		require "$PCMOJPATH/DSP/DSP_GYANKEIBA.CGI";
		DSP_GYANKEIBA();

	}elsif ($in{'SC'} eq 'GN') {
	##ＡＮＭギャンブル大帝ルーム（競馬伝レース結果ハイライト）
	##レース結果をメールでお知らせします。
	

		require "$PCMOJPATH/DSP/GN.CGI";
		GN();




	#ＡＮＭツクル君のメールでビンゴ登録ここから########################################
	}elsif ($in{'SC'} eq 'DSP_BINGOROOM') {
	##ＡＮＭツクル君のメールでビンゴルーム

		require "$PCMOJPATH/DSP/DSP_BINGOROOM.CGI";
		DSP_BINGOROOM();


	}elsif ($in{'SC'} eq 'DSP_BINGO') {
	##ＡＮＭツクル君のメールでビンゴルーム

		require "$PCMOJPATH/DSP/DSP_BINGO.CGI";
		DSP_BINGO();

	}elsif ($in{'SC'} eq 'BG') {
	##ＡＮＭツクル君のメールでビンゴルーム（ツクル君のメールでビンゴ結果ハイライト）
	##レース結果をメールでお知らせします。
	

		require "$PCMOJPATH/DSP/BG.CGI";
		BG();

	#ＡＮＭデベロッパーツール登録ここから########################################
	}elsif ($in{'SC'} eq 'DSP_DEVTOOLSROOM') {
	##ＡＮＭデベロッパーツールルーム

		require "$PCMOJPATH/DSP/DSP_DEVTOOLSROOM.CGI";
		DSP_DEVTOOLSROOM();


	#ＡＮＭ開発受注登録ここから########################################
	}elsif ($in{'SC'} eq 'DSP_DEVNAVIROOM') {
	##ＡＮＭデベロッパーツールルーム

		require "$PCMOJPATH/DSP/DSP_DEVNAVIROOM.CGI";
		DSP_DEVNAVIROOM();


	#ＡＮＭ宛名不明解除ここから########################################
	}elsif ($in{'SC'} eq 'DSP_MEMBTRKNGSCLS') {
	##ＡＮＭ宛名不明解除

		require "$PCMOJPATH/DSP/DSP_MEMBTRKNGSCLS.CGI";
		DSP_MEMBTRKNGSCLS();







##i-mode

	}elsif ($in{'SC'} eq 'ISD_MEMBLOGINCHK') {

		require "$PCMOJPATH/DSP/ISD_MEMBLOGINCHK.CGI";
		ISD_MEMBLOGINCHK();


	}elsif ($in{'SC'} eq 'ISD_ANMMAINMENU') {

		require "$PCMOJPATH/DSP/ISD_ANMMAINMENU.CGI";
		ISD_ANMMAINMENU();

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



	}elsif ($in{'SC'} eq 'ISD_GPRANKOK') {

		require "$PCMOJPATH/DSP/ISD_GPRANKOK.CGI";
		ISD_GPRANKOK();


	}elsif ($in{'SC'} eq 'ISD_GYANROOM') {

		require "$PCMOJPATH/DSP/ISD_GYANROOM.CGI";
		ISD_GYANROOM();



	}elsif ($in{'SC'} eq 'ISD_GYANKEIBA') {

		require "$PCMOJPATH/DSP/ISD_GYANKEIBA.CGI";
		ISD_GYANKEIBA();


	}elsif ($in{'SC'} eq 'ISD_WEBSELKEN') {
	##クイズ


		require "$PCMOJPATH/DSP/ISD_WEBSELKEN.CGI";
		ISD_WEBSELKEN();

	}elsif ($in{'SC'} eq 'ISD_SYOKAI') {
	##クイズ


		require "$PCMOJPATH/DSP/ISD_SYOKAI.CGI";
		ISD_SYOKAI();


	}elsif ($in{'SC'} eq 'ISD_SYOKAIOK') {
	##クイズ


		require "$PCMOJPATH/DSP/ISD_SYOKAIOK.CGI";
		ISD_SYOKAIOK();

	}elsif ($in{'SC'} eq 'ISDW') {
	#ユーザー登録画面表示

		require "$PCMOJPATH/DSP/ISDW.CGI";
		ISDW();

	}elsif ($in{'SC'} eq 'ISDWA') {
	#ユーザー登録画面表示

		require "$PCMOJPATH/DSP/ISDWA.CGI";
		ISDWA();


	}elsif ($in{'SC'} eq 'ER') {
		require "$PCMOJPATH/DSP/ER.CGI";
		ER();

	#ＷＥＢＱＡＣここから########################################
	}elsif ($in{'SC'} eq 'DSP_MEMBMAKWEBTEST') {
	#ＷＥＢＱＡＣ登録画面表示


		require "$PCMOJPATH/DSP/DSP_MEMBMAKWEBTEST.CGI";
		DSP_MEMBMAKWEBTEST();

	}elsif ($in{'SC'} eq 'DSP_MEMBMAKWEBTESTCHK') {
	#ＷＥＢＱＡＣ登録画面表示


		require "$PCMOJPATH/DSP/DSP_MEMBMAKWEBTESTCHK.CGI";
		DSP_MEMBMAKWEBTESTCHK();


	}elsif ($in{'SC'} eq 'DSP_MEMBMAKWEBTESTOK') {
	#ＷＥＢＱＡＣ登録画面表示


		require "$PCMOJPATH/DSP/DSP_MEMBMAKWEBTESTOK.CGI";
		DSP_MEMBMAKWEBTESTOK();

	}elsif ($in{'SC'} eq 'DSP_MEMBMAILMAK') {
	#メルマガ作成ツール登録画面表示


		require "$PCMOJPATH/DSP/DSP_MEMBMAILMAK.CGI";
		DSP_MEMBMAILMAK();

	}elsif ($in{'SC'} eq 'DSP_MEMBMAILMAKSECOK') {
	#メルマガ作成ツール登録画面表示


		require "$PCMOJPATH/DSP/DSP_MEMBMAILMAKSECOK.CGI";
		DSP_MEMBMAILMAKSECOK();

	}elsif ($in{'SC'} eq 'DSP_MEMBMAILMAKSECOKMAIL') {
	#メルマガ作成ツール登録画面表示

		require "$PCMOJPATH/DSP/DSP_MEMBMAILMAKSECOKMAIL.CGI";
		DSP_MEMBMAILMAKSECOKMAIL();


	}elsif ($in{'SC'} eq 'MSW') {
	#ユーザー登録画面表示

		require "$PCMOJPATH/DSP/MSW.CGI";
		MSW();

	}elsif ($in{'SC'} eq 'MSA') {
	#ユーザー登録画面表示

		require "$PCMOJPATH/DSP/MSA.CGI";
		MSA();

	}elsif ($in{'SC'} eq 'MSAT') {
	#ユーザー登録画面表示

		require "$PCMOJPATH/DSP/MSAT.CGI";
		MSAT();


	}elsif ($in{'SC'} eq 'W') {
	#ユーザー登録画面表示

		require "$PCMOJPATH/DSP/W.CGI";
		W();




	}elsif ($in{'SC'} eq 'WA') {
	#ユーザー登録画面表示

		require "$PCMOJPATH/DSP/WA.CGI";
		WA();

	}elsif ($in{'SC'} eq 'DSP_USERMAIL') {
	##メール受信閲覧リスト


		require "$PCMOJPATH/DSP/DSP_USERMAIL.CGI";
		DSP_USERMAIL();

	}elsif ($in{'SC'} eq 'DSP_USERMAILB') {
	##メール受信閲覧リスト(本文）


		require "$PCMOJPATH/DSP/DSP_USERMAILB.CGI";
		DSP_USERMAILB();


	}elsif ($in{'SC'} eq 'DSP_MGZDM') {
	##ＡＮＭスピードくじここから

		require "$PCMOJPATH/DSP/DSP_MGZDM.CGI";
		DSP_MGZDM();


	}elsif ($in{'SC'} eq 'DSP_MGZDMOK') {
	##ＡＮＭスピードくじここから

		require "$PCMOJPATH/DSP/DSP_MGZDMOK.CGI";
		DSP_MGZDMOK();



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



	#ＡＮＭ管理ここから########################################
	}elsif ($in{'SC'} eq 'DSP_MGZEMAIL') {
	##ＡＮＭメールマガジン購読・解除


		require "$PCMOJPATH/DSP/DSP_MGZEMAIL.CGI";
		DSP_MGZEMAIL();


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



	#ＡＮＭ管理ここから########################################
	}elsif ($in{'SC'} eq 'DSP_MEMBKENSAK') {
	##ＡＮＭユーザー検索


		require "$PCMOJPATH/DSP/DSP_MEMBKENSAK.CGI";
		DSP_MEMBKENSAK();

	}elsif ($in{'SC'} eq 'DSP_MEMBKENSAKOK') {
	##ＡＮＭユーザー検索


		require "$PCMOJPATH/DSP/DSP_MEMBKENSAKOK.CGI";
		DSP_MEMBKENSAKOK();



	#ＡＮＭ広告管理ここから########################################
	}elsif ($in{'SC'} eq 'DSP_ADDADCONTENT') {
	##ＡＮＭ広告項目登録


		require "$PCMOJPATH/DSP/DSP_ADDADCONTENT.CGI";
		DSP_ADDADCONTENT();


	}elsif ($in{'SC'} eq 'DSP_ADDADCONTENTOK') {
	##ＡＮＭ広告項目登録処理


		require "$PCMOJPATH/DSP/DSP_ADDADCONTENTOK.CGI";
		DSP_ADDADCONTENTOK();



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





	}elsif ($in{'SC'} eq 'DSP_MEMBINFO') {
	##問い合わせツール


		require "$PCMOJPATH/DSP/DSP_MEMBINFO.CGI";
		DSP_MEMBINFO();

	}elsif ($in{'SC'} eq 'DSP_MEMBINFOOK') {
	##問い合わせツール


		require "$PCMOJPATH/DSP/DSP_MEMBINFOOK.CGI";
		DSP_MEMBINFOOK();


	}elsif ($in{'SC'} eq 'DSP_MEMBINFOOK') {
	##問い合わせツール


		require "$PCMOJPATH/DSP/DSP_MEMBINFOOK.CGI";
		DSP_MEMBINFOOK();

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

	}elsif ($in{'SC'} eq 'DSP_SYSOSTSOK') {
	##ＡＮＭオーダーステータス項目登録処理


		require "$PCMOJPATH/DSP/DSP_SYSOSTSOK.CGI";
		DSP_SYSOSTSOK();


	}elsif ($in{'SC'} eq 'DSP_SYSSEX') {
	##ＡＮＭ性別項目登録


		require "$PCMOJPATH/DSP/DSP_SYSSEX.CGI";
		DSP_SYSSEX();


	}elsif ($in{'SC'} eq 'DSP_SYSSEXOK') {
	##ＡＮＭ性別項目登録処理


		require "$PCMOJPATH/DSP/DSP_SYSSEXOK.CGI";
		DSP_SYSSEXOK();

	}elsif ($in{'SC'} eq 'DSP_SYSSYOKU') {
	##ＡＮＭ職業項目登録


		require "$PCMOJPATH/DSP/DSP_SYSSYOKU.CGI";
		DSP_SYSSYOKU();


	}elsif ($in{'SC'} eq 'DSP_SYSSYOKUOK') {
	##ＡＮＭ職業項目登録処理


		require "$PCMOJPATH/DSP/DSP_SYSSYOKUOK.CGI";
		DSP_SYSSYOKUOK();


	}elsif ($in{'SC'} eq 'DSP_SYSNENDAI') {
	##ＡＮＭ年代項目登録


		require "$PCMOJPATH/DSP/DSP_SYSNENDAI.CGI";
		DSP_SYSNENDAI();


	}elsif ($in{'SC'} eq 'DSP_SYSNENDAIOK') {
	##ＡＮＭ年代項目登録処理


		require "$PCMOJPATH/DSP/DSP_SYSNENDAIOK.CGI";
		DSP_SYSNENDAIOK();


	}elsif ($in{'SC'} eq 'DSP_SYSBRD') {
	##ＡＮＭ血液型項目登録


		require "$PCMOJPATH/DSP/DSP_SYSBRD.CGI";
		DSP_SYSBRD();


	}elsif ($in{'SC'} eq 'DSP_SYSBRDOK') {
	##ＡＮＭ血液型項目登録処理


		require "$PCMOJPATH/DSP/DSP_SYSBRDOK.CGI";
		DSP_SYSBRDOK();


	}elsif ($in{'SC'} eq 'DSP_SYSJANRU') {
	##ＡＮＭジャンル項目登録


		require "$PCMOJPATH/DSP/DSP_SYSJANRU.CGI";
		DSP_SYSJANRU();


	}elsif ($in{'SC'} eq 'DSP_SYSJANRUOK') {
	##ＡＮＭジャンル項目登録処理


		require "$PCMOJPATH/DSP/DSP_SYSJANRUOK.CGI";
		DSP_SYSJANRUOK();


	}elsif ($in{'SC'} eq 'DSP_SYSAR') {
	##ＡＮＭエリア項目登録


		require "$PCMOJPATH/DSP/DSP_SYSAR.CGI";
		DSP_SYSAR();


	}elsif ($in{'SC'} eq 'DSP_SYSAROK') {
	##ＡＮＭエリア項目登録処理


		require "$PCMOJPATH/DSP/DSP_SYSAROK.CGI";
		DSP_SYSAROK();


	}elsif ($in{'SC'} eq 'DSP_SYSADRKEN') {
	##ＡＮＭ都道府県項目登録


		require "$PCMOJPATH/DSP/DSP_SYSADRKEN.CGI";
		DSP_SYSADRKEN();


	}elsif ($in{'SC'} eq 'DSP_SYSADRKENOK') {
	##ＡＮＭ都道府県項目登録処理


		require "$PCMOJPATH/DSP/DSP_SYSADRKENOK.CGI";
		DSP_SYSADRKENOK();


	}elsif ($in{'SC'} eq 'DSP_SYSJYUSYO') {
	##ＡＮＭ市町村郡項目登録


		require "$PCMOJPATH/DSP/DSP_SYSJYUSYO.CGI";
		DSP_SYSJYUSYO();


	}elsif ($in{'SC'} eq 'DSP_SYSJYUSYOOK') {
	##ＡＮＭ市町村郡項目登録処理


		require "$PCMOJPATH/DSP/DSP_SYSJYUSYOOK.CGI";
		DSP_SYSJYUSYOOK();



	}elsif ($in{'SC'} eq 'DSP_SYSARADRKENJYUSYO') {
	##ＡＮＭエリア・都道府県・市町村郡のリンク項目登録


		require "$PCMOJPATH/DSP/DSP_SYSARADRKENJYUSYO.CGI";
		DSP_SYSARADRKENJYUSYO();


	}elsif ($in{'SC'} eq 'DSP_SYSARADRKENJYUSYOOK') {
	##ＡＮＭエリア・都道府県・市町村郡のリンク項目登録処理


		require "$PCMOJPATH/DSP/DSP_SYSARADRKENJYUSYOOK.CGI";
		DSP_SYSARADRKENJYUSYOOK();



	}elsif ($in{'SC'} eq 'DSP_SYSYEAR') {
	##ＡＮＭ西暦年項目登録


		require "$PCMOJPATH/DSP/DSP_SYSYEAR.CGI";
		DSP_SYSYEAR();

	}elsif ($in{'SC'} eq 'DSP_SYSYEAROK') {
	##ＡＮＭ西暦年項目登録処理



		require "$PCMOJPATH/DSP/DSP_SYSYEAROK.CGI";
		DSP_SYSYEAROK();


	}elsif ($in{'SC'} eq 'DSP_SYSMONTH') {
	##ＡＮＭ月項目登録


		require "$PCMOJPATH/DSP/DSP_SYSMONTH.CGI";
		DSP_SYSMONTH();


	}elsif ($in{'SC'} eq 'DSP_SYSMONTHOK') {
	##ＡＮＭ月項目登録処理


		require "$PCMOJPATH/DSP/DSP_SYSMONTHOK.CGI";
		DSP_SYSMONTHOK();


	}elsif ($in{'SC'} eq 'DSP_SYSDAY') {
	##ＡＮＭ日項目登録


		require "$PCMOJPATH/DSP/DSP_SYSDAY.CGI";
		DSP_SYSDAY();


	}elsif ($in{'SC'} eq 'DSP_SYSDAYOK') {
	##ＡＮＭ日項目登録処理


		require "$PCMOJPATH/DSP/DSP_SYSDAYOK.CGI";
		DSP_SYSDAYOK();


	}elsif ($in{'SC'} eq 'DSP_SYSMF') {
	##ＯＰＴ宛名不明メールアドレスデータインポート処理


		require "$PCMOJPATH/DSP/DSP_SYSMF.CGI";
		DSP_SYSMF();

	}elsif ($in{'SC'} eq 'DSP_SYSFREEMF') {
	##ＯＰＴ宛名不明メールアドレスデータインポート処理


		require "$PCMOJPATH/DSP/DSP_SYSFREEMF.CGI";
		DSP_SYSFREEMF();


	}elsif ($in{'SC'} eq 'BAT_NEWMEMBTRKOK') {
	##ＯＰＴ宛名不明メールアドレスデータインポート処理


		require "$PCMOJPATH/DSP/BAT_NEWMEMBTRKOK.CGI";
		BAT_NEWMEMBTRKOK();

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
