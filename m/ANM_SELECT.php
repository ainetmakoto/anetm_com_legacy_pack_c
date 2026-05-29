<?php

//!/usr/local/bin/perl
////////////////////////////////////////////////////////////////////////////////////
//  フォームから値を取得し変数にセットする  2000.03.25
//
//	引数 IN   フォームから送られてきたデータ(POST)
//	引数 OUT  一覧変数
//	
//	備考
//  			AiNetMakotoSystems
//  			Makoto.Tsurumaru
////////////////////////////////////////////////////////////////////////////////////
function ANM_SELECT (){


	//ＡＮＭ関連ここから////////////////////////////////////////////////////////////////////////////////
	if ($SC == 'DSP_ANMMAINMENU') {
	////ＡＮＭログイン後


		require_once("$PCMOJPATH/DSPPHP/DSP_ANMMAINMENU.php");
		DSP_ANMMAINMENU();

	}else if ($SC == 'R') {
	////ＡＮＭスピードくじここから


		require_once("$PCMOJPATH/DSPPHP/R.php");
		R();

	}else if ($SC == 'DSP_SPDATARI') {
	////ＡＮＭスピードくじここから

		require_once("$PCMOJPATH/DSPPHP/DSP_SPDATARI.php");
		DSP_SPDATARI();



	//ＡＮＭサブルーチンコールのダブり関連ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'ACT_REFHTM') {
	////ＡＮＭサブルーチンコールのダブり


		require_once("$PCMOJPATH/DSPPHP/ACT_REFHTM.php");
		ACT_REFHTM();

	}else if ($SC == 'DSP_MEMBLOGINCHK') {
	////ＡＮＭログインここから


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBLOGINCHK.php");
		DSP_MEMBLOGINCHK();

	}else if ($SC == 'DSP_MEMBLOGINCHKA') {
	////ＡＮＭログインここから


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBLOGINCHKA.php");
		DSP_MEMBLOGINCHKA();


	}else if ($SC == 'IS') {
	////ＡＮＭログインここから


		require_once("$PCMOJPATH/DSPPHP/IS.php");
		IS();

	}else if ($SC == 'DSP_MEMBTRKKAKU') {
	////ＡＮＭ登録情報の変更・確認


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBTRKKAKU.php");
		DSP_MEMBTRKKAKU();

	}else if ($SC == 'NEWMB') {
	////ＯＰＴＩＮＤＥＸページ（メンバー登録画面　紹介によるもの）登録処理完了


		require_once("$PCMOJPATH/DSPPHP/NEWMB.php");
		NEWMB();


	}else if ($SC == 'DSP_NEWMEMBTRKOK') {
	////ＯＰＴＩＮＤＥＸページ（メンバー登録画面　紹介によるもの）登録処理完了


		require_once("$PCMOJPATH/DSPPHP/DSP_NEWMEMBTRKOK.php");
		DSP_NEWMEMBTRKOK();

	//ＯＰＴパスワード通知ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_RETPASS') {
	////ＯＰＴログインここから


		require_once("$PCMOJPATH/DSPPHP/DSP_RETPASS.php");
		DSP_RETPASS();


	}else if ($SC == 'DSP_RETPASSOK') {
	////ＯＰＴログインここから


		require_once("$PCMOJPATH/DSPPHP/DSP_RETPASSOK.php");
		DSP_RETPASSOK();


	//ＯＰＴランキング関連ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_GPTOPRANK') {
	////ＯＰＴＧＰランキングトップ１００


		require_once("$PCMOJPATH/DSPPHP/DSP_GPTOPRANK.php");
		DSP_GPTOPRANK();


	}else if ($SC == 'DSP_GPWRSRANK') {
	////ＯＰＴＧＰランキングワースト１００


		require_once("$PCMOJPATH/DSPPHP/DSP_GPWRSRANK.php");
		DSP_GPWRSRANK();


	}else if ($SC == 'DSP_GPTOPRANK2') {
	////ＯＰＴＧＰランキングトップ１０００


		require_once("$PCMOJPATH/DSPPHP/DSP_GPTOPRANK2.php");
		DSP_GPTOPRANK2();


	}else if ($SC == 'DSP_GPWRSRANK2') {
	////ＯＰＴＧＰランキングワースト１０００


		require_once("$PCMOJPATH/DSPPHP/DSP_GPWRSRANK2.php");
		DSP_GPWRSRANK2();



	}else if ($SC == 'DSP_GPRANK') {
	////ＯＰＴＧＰランキング期間指定


		require_once("$PCMOJPATH/DSPPHP/DSP_GPRANK.php");
		DSP_GPRANK();


	}else if ($SC == 'DSP_GPRANKOKCHK') {
	////ＯＰＴＧＰランキング期間指定


		require_once("$PCMOJPATH/DSPPHP/DSP_GPRANKOKCHK.php");
		DSP_GPRANKOKCHK();



	//ＡＮＭメールフレンド登録ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_MFMEMBTRKROOM') {
	////ＡＮＭメールフレンドルーム

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTRKROOM.php");
		DSP_MFMEMBTRKROOM();


	}else if ($SC == 'DSP_MFMEMBKENSAKROOM') {
	////ＡＮＭメールフレンド検索ローム

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBKENSAKROOM.php");
		DSP_MFMEMBKENSAKROOM();

	}else if ($SC == 'DSP_MFMEMBKENSAKADAT') {
	////ＡＮＭメールフレンド検索趣味の条件

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBKENSAKADAT.php");
		DSP_MFMEMBKENSAKADAT();

	}else if ($SC == 'DSP_MFMEMBKENSAKADRKEN') {
	////ＡＮＭメールフレンド検索地域の条件

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBKENSAKADRKEN.php");
		DSP_MFMEMBKENSAKADRKEN();

	}else if ($SC == 'DSP_MFMEMBKENSAKNENDAI') {
	////ＡＮＭメールフレンド検索年代の条件

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBKENSAKNENDAI.php");
		DSP_MFMEMBKENSAKNENDAI();

	}else if ($SC == 'DSP_MFMEMBKENSAKKOSEI') {
	////ＡＮＭメールフレンド検索性格の条件

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBKENSAKKOSEI.php");
		DSP_MFMEMBKENSAKKOSEI();


	}else if ($SC == 'DSP_MFMEMBKENSAKALL') {
	////ＡＮＭメールフレンド条件なし新着順

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBKENSAKALL.php");
		DSP_MFMEMBKENSAKALL();


	}else if ($SC == 'DSP_MFMEMBKENSAK') {
	////ＡＮＭメールフレンド検索複雑な条件

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBKENSAK.php");
		DSP_MFMEMBKENSAK();

	}else if ($SC == 'DSP_MFMEMBKENSAKOK') {
	////ＡＮＭメールフレンド検索結果

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBKENSAKOK.php");
		DSP_MFMEMBKENSAKOK();


	}else if ($SC == 'DSP_MFMEMBTRK') {
	////ＡＮＭメールフレンド登録

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTRK.php");
		DSP_MFMEMBTRK();

	}else if ($SC == 'DSP_MFMEMBTRKKAKU') {
	////ＡＮＭメールフレンド登録

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTRKKAKU.php");
		DSP_MFMEMBTRKKAKU();

	}else if ($SC == 'DSP_MFMEMBTRKOK') {
	////ＡＮＭメールフレンド登録

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTRKOK.php");
		DSP_MFMEMBTRKOK();



	}else if ($SC == 'DSP_MFMEMBTRKDTL') {
	////ＡＮＭメールフレンド詳細情報

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTRKDTL.php");
		DSP_MFMEMBTRKDTL();


	}else if ($SC == 'DSP_MFMEMBEMAIL') {
	////ＡＮＭメールフレンドメール交換

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBEMAIL.php");
		DSP_MFMEMBEMAIL();

	}else if ($SC == 'DSP_MFMEMBEMAILKAKU') {
	////ＡＮＭメールフレンドメール交換確認

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBEMAILKAKU.php");
		DSP_MFMEMBEMAILKAKU();


	}else if ($SC == 'DSP_MFMEMBEMAILOK') {
	////ＡＮＭメールフレンドメール交換メール送信

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBEMAILOK.php");
		DSP_MFMEMBEMAILOK();





	}else if ($SC == 'DSP_MFMEMBISDEMAIL') {
	////ＡＮＭメールフレンドメール交換

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBISDEMAIL.php");
		DSP_MFMEMBISDEMAIL();

	}else if ($SC == 'DSP_MFMEMBISDEMAILKAKU') {
	////ＡＮＭメールフレンドメール交換確認

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBISDEMAILKAKU.php");
		DSP_MFMEMBISDEMAILKAKU();


	}else if ($SC == 'DSP_MFMEMBISDEMAILOK') {
	////ＡＮＭメールフレンドメール交換メール送信

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBISDEMAILOK.php");
		DSP_MFMEMBISDEMAILOK();




	}else if ($SC == 'DSP_MFMEMBTRKDEL') {
	////ＡＮＭメールフレンドを拒否する

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTRKDEL.php");
		DSP_MFMEMBTRKDEL();

//	}else if ($SC == 'DSP_MFMEMBTRKDELKAKU') {
//	////ＡＮＭメールフレンドを拒否する確認
//
//		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTRKDELKAKU.php");
//		DSP_MFMEMBTRKDELKAKU();

	}else if ($SC == 'DSP_MFMEMBTRKDELOK') {
	////ＡＮＭメールフレンドを拒否確定

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTRKDELOK.php");
		DSP_MFMEMBTRKDELOK();



	}else if ($SC == 'DSP_MFMEMBTRKFROMDEL') {
	////ＡＮＭメールフレンドを拒否する

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTRKFROMDEL.php");
		DSP_MFMEMBTRKFROMDEL();

//	}else if ($SC == 'DSP_MFMEMBTRKFROMDELKAKU') {
//	////ＡＮＭメールフレンドを拒否する確認
//
//		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTRKFROMDELKAKU.php");
//		DSP_MFMEMBTRKFROMDELKAKU();

	}else if ($SC == 'DSP_MFMEMBTRKFROMDELOK') {
	////ＡＮＭメールフレンドを拒否確定

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTRKFROMDELOK.php");
		DSP_MFMEMBTRKFROMDELOK();



	}else if ($SC == 'DSP_MFMEMBTRKFROMKENDEL') {
	////ＡＮＭメールフレンドを拒否する

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTRKFROMKENDEL.php");
		DSP_MFMEMBTRKFROMKENDEL();

//	}else if ($SC == 'DSP_MFMEMBTRKFROMKENDELKAKU') {
//	////ＡＮＭメールフレンドを拒否する確認
//
//		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTRKFROMKENDELKAKU.php");
//		DSP_MFMEMBTRKFROMKENDELKAKU();

	}else if ($SC == 'DSP_MFMEMBTRKFROMKENDELOK') {
	////ＡＮＭメールフレンドを拒否確定

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTRKFROMKENDELOK.php");
		DSP_MFMEMBTRKFROMKENDELOK();



	}else if ($SC == 'DSP_MFMEMBTOEMAIL') {
	////ＡＮＭメールフレンドメール交換返信

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTOEMAIL.php");
		DSP_MFMEMBTOEMAIL();

	}else if ($SC == 'DSP_MFMEMBTOEMAILKAKU') {
	////ＡＮＭメールフレンドメール交換返信確認

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTOEMAILKAKU.php");
		DSP_MFMEMBTOEMAILKAKU();


	}else if ($SC == 'DSP_MFMEMBTOEMAILOK') {
	////ＡＮＭメールフレンドメール交換メール送信（返信）

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTOEMAILOK.php");
		DSP_MFMEMBTOEMAILOK();



	}else if ($SC == 'DSP_MFMEMBTOISDEMAIL') {
	////ＡＮＭメールフレンドメール交換返信

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTOISDEMAIL.php");
		DSP_MFMEMBTOISDEMAIL();

	}else if ($SC == 'DSP_MFMEMBTOISDEMAILKAKU') {
	////ＡＮＭメールフレンドメール交換返信確認

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTOISDEMAILKAKU.php");
		DSP_MFMEMBTOISDEMAILKAKU();


	}else if ($SC == 'DSP_MFMEMBTOISDEMAILOK') {
	////ＡＮＭメールフレンドメール交換メール送信（返信）

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBTOISDEMAILOK.php");
		DSP_MFMEMBTOISDEMAILOK();




	}else if ($SC == 'DSP_MFMEMBNGEMAIL') {
	////ＡＮＭメールフレンドルール違反通知

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBNGEMAIL.php");
		DSP_MFMEMBNGEMAIL();

	}else if ($SC == 'DSP_MFMEMBNGEMAILKAKU') {
	////ＡＮＭメールフレンドルール違反通知確認

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBNGEMAILKAKU.php");
		DSP_MFMEMBNGEMAILKAKU();


	}else if ($SC == 'DSP_MFMEMBNGEMAILOK') {
	////ＡＮＭメールフレンドルール違反通知送信（返信）

		require_once("$PCMOJPATH/DSPPHP/DSP_MFMEMBNGEMAILOK.php");
		DSP_MFMEMBNGEMAILOK();




	}else if ($SC == 'TET') {
	////ＡＮＭメールフレンドメールジャンプ

		require_once("$PCMOJPATH/DSPPHP/TET.php");
		TET();

	}else if ($SC == 'TED') {
	////ＡＮＭメールフレンドメールジャンプ

		require_once("$PCMOJPATH/DSPPHP/TED.php");
		TED();


////ＡＮＭメールフレンド登録
////ここまで



////ＡＮＭデベロッパーツール登録
////ここから

	}else if ($SC == 'DSP_DTMEMBKENSAK') {
	////ＡＮＭデベロッパーツール検索複雑な条件

		require_once("$PCMOJPATH/DSPPHP/DSP_DTMEMBKENSAK.php");
		DSP_DTMEMBKENSAK();

	}else if ($SC == 'DSP_DTMEMBKENSAKOK') {
	////ＡＮＭデベロッパーツール検索結果

		require_once("$PCMOJPATH/DSPPHP/DSP_DTMEMBKENSAKOK.php");
		DSP_DTMEMBKENSAKOK();


	}else if ($SC == 'DSP_DTMEMBTRK') {
	////ＡＮＭデベロッパーツール登録

		require_once("$PCMOJPATH/DSPPHP/DSP_DTMEMBTRK.php");
		DSP_DTMEMBTRK();

	}else if ($SC == 'DSP_DTMEMBTRKKAKU') {
	////ＡＮＭデベロッパーツール登録

		require_once("$PCMOJPATH/DSPPHP/DSP_DTMEMBTRKKAKU.php");
		DSP_DTMEMBTRKKAKU();

	}else if ($SC == 'DSP_DTMEMBTRKOK') {
	////ＡＮＭデベロッパーツール登録

		require_once("$PCMOJPATH/DSPPHP/DSP_DTMEMBTRKOK.php");
		DSP_DTMEMBTRKOK();



	}else if ($SC == 'DSP_DTMEMBTRKDTL') {
	////ＡＮＭデベロッパーツール詳細情報

		require_once("$PCMOJPATH/DSPPHP/DSP_DTMEMBTRKDTL.php");
		DSP_DTMEMBTRKDTL();

	}else if ($SC == 'DTDTL') {
	////ＡＮＭデベロッパーツール詳細情報

		require_once("$PCMOJPATH/DSPPHP/DTDTL.php");
		DTDTL();


////ＡＮＭデベロッパーツール登録
////ここまで



	//ユーザー解約ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_MEMBKAIYAKU') {


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBKAIYAKU.php");
		DSP_MEMBKAIYAKU();

	}else if ($SC == 'DSP_MEMBKAIYAKUOK') {


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBKAIYAKUOK.php");
		DSP_MEMBKAIYAKUOK();








	}else if ($SC == 'DSP_CLKMGZMSGTRK') {
	////めるＣＯＭメンバーメールマガジン配信メッセージ登録

		require_once("$PCMOJPATH/DSPPHP/DSP_CLKMGZMSGTRK.php");
		DSP_CLKMGZMSGTRK();

	}else if ($SC == 'DSP_CLKMGZMSGTRKKAKU') {
	////めるＣＯＭメンバーメールマガジン配信メッセージ登録確認

		require_once("$PCMOJPATH/DSPPHP/DSP_CLKMGZMSGTRKKAKU.php");
		DSP_CLKMGZMSGTRKKAKU();


	}else if ($SC == 'DSP_CLKMGZMSGTRKOK') {
	////めるＣＯＭメンバーメールマガジン配信メッセージ登録完了

		require_once("$PCMOJPATH/DSPPHP/DSP_CLKMGZMSGTRKOK.php");
		DSP_CLKMGZMSGTRKOK();





//	//ＡＮＭサブルーチンコールのダブり関連ここから////////////////////////////////////////////////////////////////////////////////
//	}else if ($SC == 'DSP_ANMADMINMAINMENU') {
//	////ＡＮＭログイン後
//
//
//		require_once("$PCMOJPATH/DSPPHP/DSP_ANMADMINMAINMENU.php");
//		DSP_ANMADMINMAINMENU();
//

	//ＡＮＭ登録情報の変更・確認ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_MEMBTRKUPD') {
	////ＡＮＭ登録情報の変更・確認


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBTRKUPD.php");
		DSP_MEMBTRKUPD();

	}else if ($SC == 'DSP_MEMBTRKUPDKAKU') {
	////ＡＮＭ登録情報の変更・確認


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBTRKUPDKAKU.php");
		DSP_MEMBTRKUPDKAKU();


	}else if ($SC == 'DSP_MEMBTRKUPDOK') {
	////ＡＮＭ登録情報の変更・確認


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBTRKUPDOK.php");
		DSP_MEMBTRKUPDOK();





	//ＡＮＭパスワード通知ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_RETPASS') {
	////ＡＮＭログインここから


		require_once("$PCMOJPATH/DSPPHP/DSP_RETPASS.php");
		DSP_RETPASS();


	}else if ($SC == 'DSP_RETPASSOK') {
	////ＡＮＭログインここから


		require_once("$PCMOJPATH/DSPPHP/DSP_RETPASSOK.php");
		DSP_RETPASSOK();


	//ツクル君の独り言関連ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_HITORIGOTOROOM') {
	////ツクル君の独り言


		require_once("$PCMOJPATH/DSPPHP/DSP_HITORIGOTOROOM.php");
		DSP_HITORIGOTOROOM();


	}else if ($SC == 'DSP_MGZMEMBTRKKAKU') {
	////ツクル君の独り言メールマガジンページ購読

		require_once("$PCMOJPATH/DSPPHP/DSP_MGZMEMBTRKKAKU.php");
		DSP_MGZMEMBTRKKAKU();

	}else if ($SC == 'DSP_MGZMEMBTRKUPDOK') {
	////ツクル君の独り言メールマガジンページ購読

		require_once("$PCMOJPATH/DSPPHP/DSP_MGZMEMBTRKUPDOK.php");
		DSP_MGZMEMBTRKUPDOK();

	//ＶＮＱ関連ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_WEBSELKEN') {
	////クイズ


		require_once("$PCMOJPATH/DSPPHP/DSP_WEBSELKEN.php");
		DSP_WEBSELKEN();


	}else if ($SC == 'DSP_WEBSELWRT') {
	////クイズ


		require_once("$PCMOJPATH/DSPPHP/DSP_WEBSELWRT.php");
		DSP_WEBSELWRT();

	}else if ($SC == 'DSP_WEBSELANS') {
	////クイズ


		require_once("$PCMOJPATH/DSPPHP/DSP_WEBSELANS.php");
		DSP_WEBSELANS();





	//ＡＮＭギャンブル大帝登録ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_GYANROOM') {
	////ＡＮＭギャンブル大帝ルーム

		require_once("$PCMOJPATH/DSPPHP/DSP_GYANROOM.php");
		DSP_GYANROOM();


	}else if ($SC == 'DSP_GYANMONST') {
	////ＡＮＭギャンブル大帝ルーム（モンスターハウス）

		require_once("$PCMOJPATH/DSPPHP/DSP_GYANMONST.php");
		DSP_GYANMONST();


	}else if ($SC == 'DSP_GYANKEIBA') {
	////ＡＮＭギャンブル大帝ルーム（競馬伝）

		require_once("$PCMOJPATH/DSPPHP/DSP_GYANKEIBA.php");
		DSP_GYANKEIBA();

	}else if ($SC == 'GN') {
	////ＡＮＭギャンブル大帝ルーム（競馬伝レース結果ハイライト）
	////レース結果をメールでお知らせします。
	

		require_once("$PCMOJPATH/DSPPHP/GN.php");
		GN();




	//ＡＮＭツクル君のメールでビンゴ登録ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_BINGOROOM') {
	////ＡＮＭツクル君のメールでビンゴルーム

		require_once("$PCMOJPATH/DSPPHP/DSP_BINGOROOM.php");
		DSP_BINGOROOM();


	}else if ($SC == 'DSP_BINGO') {
	////ＡＮＭツクル君のメールでビンゴルーム

		require_once("$PCMOJPATH/DSPPHP/DSP_BINGO.php");
		DSP_BINGO();

	}else if ($SC == 'BG') {
	////ＡＮＭツクル君のメールでビンゴルーム（ツクル君のメールでビンゴ結果ハイライト）
	////レース結果をメールでお知らせします。
	

		require_once("$PCMOJPATH/DSPPHP/BG.php");
		BG();

	//ＡＮＭデベロッパーツール登録ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_DEVTOOLSROOM') {
	////ＡＮＭデベロッパーツールルーム

		require_once("$PCMOJPATH/DSPPHP/DSP_DEVTOOLSROOM.php");
		DSP_DEVTOOLSROOM();


	//ＡＮＭ開発受注登録ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_DEVNAVIROOM') {
	////ＡＮＭデベロッパーツールルーム

		require_once("$PCMOJPATH/DSPPHP/DSP_DEVNAVIROOM.php");
		DSP_DEVNAVIROOM();


	//ＡＮＭ宛名不明解除ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_MEMBTRKNGSCLS') {
	////ＡＮＭ宛名不明解除

		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBTRKNGSCLS.php");
		DSP_MEMBTRKNGSCLS();







////i-mode

	}else if ($SC == 'ISD_MEMBLOGINCHK') {

		require_once("$PCMOJPATH/DSPPHP/ISD_MEMBLOGINCHK.php");
		ISD_MEMBLOGINCHK();


	}else if ($SC == 'ISD_ANMMAINMENU') {

		require_once("$PCMOJPATH/DSPPHP/ISD_ANMMAINMENU.php");
		ISD_ANMMAINMENU();

	}else if ($SC == 'ISD_MEMBKAIYAKU') {

		require_once("$PCMOJPATH/DSPPHP/ISD_MEMBKAIYAKU.php");
		ISD_MEMBKAIYAKU();

	}else if ($SC == 'ISD_MEMBKAIYAKUOK') {

		require_once("$PCMOJPATH/DSPPHP/ISD_MEMBKAIYAKUOK.php");
		ISD_MEMBKAIYAKUOK();

	}else if ($SC == 'ISD_MEMBTRKUPD') {

		require_once("$PCMOJPATH/DSPPHP/ISD_MEMBTRKUPD.php");
		ISD_MEMBTRKUPD();

	}else if ($SC == 'ISD_MEMBTRKUPDOK') {

		require_once("$PCMOJPATH/DSPPHP/ISD_MEMBTRKUPDOK.php");
		ISD_MEMBTRKUPDOK();

	}else if ($SC == 'ISD_NEWMEMBTRKOK') {

		require_once("$PCMOJPATH/DSPPHP/ISD_NEWMEMBTRKOK.php");
		ISD_NEWMEMBTRKOK();


	}else if ($SC == 'ML') {

		require_once("$PCMOJPATH/DSPPHP/ML.php");
		ML();


	}else if ($SC == 'ISD_BINGOROOM') {

		require_once("$PCMOJPATH/DSPPHP/ISD_BINGOROOM.php");
		ISD_BINGOROOM();

	}else if ($SC == 'ISD_BINGO') {

		require_once("$PCMOJPATH/DSPPHP/ISD_BINGO.php");
		ISD_BINGO();



	}else if ($SC == 'ISD_GPRANKOK') {

		require_once("$PCMOJPATH/DSPPHP/ISD_GPRANKOK.php");
		ISD_GPRANKOK();







	//ＷＥＢＱＡＣここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_MEMBMAKWEBTEST') {
	//ＷＥＢＱＡＣ登録画面表示


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBMAKWEBTEST.php");
		DSP_MEMBMAKWEBTEST();

	}else if ($SC == 'DSP_MEMBMAKWEBTESTCHK') {
	//ＷＥＢＱＡＣ登録画面表示


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBMAKWEBTESTCHK.php");
		DSP_MEMBMAKWEBTESTCHK();


	}else if ($SC == 'DSP_MEMBMAKWEBTESTOK') {
	//ＷＥＢＱＡＣ登録画面表示


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBMAKWEBTESTOK.php");
		DSP_MEMBMAKWEBTESTOK();

	}else if ($SC == 'DSP_MEMBMAILMAK') {
	//メルマガ作成ツール登録画面表示


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBMAILMAK.php");
		DSP_MEMBMAILMAK();

	}else if ($SC == 'DSP_MEMBMAILMAKSECOK') {
	//メルマガ作成ツール登録画面表示


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBMAILMAKSECOK.php");
		DSP_MEMBMAILMAKSECOK();

	}else if ($SC == 'DSP_MEMBMAILMAKSECOKMAIL') {
	//メルマガ作成ツール登録画面表示

		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBMAILMAKSECOKMAIL.php");
		DSP_MEMBMAILMAKSECOKMAIL();


	}else if ($SC == 'MSW') {
	//ユーザー登録画面表示

		require_once("$PCMOJPATH/DSPPHP/MSW.php");
		MSW();

	}else if ($SC == 'MSA') {
	//ユーザー登録画面表示

		require_once("$PCMOJPATH/DSPPHP/MSA.php");
		MSA();

	}else if ($SC == 'MSAT') {
	//ユーザー登録画面表示

		require_once("$PCMOJPATH/DSPPHP/MSAT.php");
		MSAT();


	}else if ($SC == 'W') {
	//ユーザー登録画面表示

		require_once("$PCMOJPATH/DSPPHP/W.php");
		W();




	}else if ($SC == 'WA') {
	//ユーザー登録画面表示

		require_once("$PCMOJPATH/DSPPHP/WA.php");
		WA();






	//メールマガジン登録ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_MGZTRK') {
	////メールマガジン登録または変更


		require_once("$PCMOJPATH/DSPPHP/DSP_MGZTRK.php");
		DSP_MGZTRK();


	}else if ($SC == 'DSP_MGZTRKKAKU') {
	////メールマガジン登録または変更確認


		require_once("$PCMOJPATH/DSPPHP/DSP_MGZTRKKAKU.php");
		DSP_MGZTRKKAKU();


	}else if ($SC == 'DSP_MGZTRKOK') {
	////メールマガジン登録または変更完了


		require_once("$PCMOJPATH/DSPPHP/DSP_MGZTRKOK.php");
		DSP_MGZTRKOK();


	}else if ($SC == 'DSP_MGZLIST') {
	////メールマガジン登録または変更完了


		require_once("$PCMOJPATH/DSPPHP/DSP_MGZLIST.php");
		DSP_MGZLIST();


	}else if ($SC == 'DSP_MGZDMTRKLIST') {
	////メールマガジン配信予約登録

		require_once("$PCMOJPATH/DSPPHP/DSP_MGZDMTRKLIST.php");
		DSP_MGZDMTRKLIST();

	}else if ($SC == 'DSP_MGZDMTRK') {
	////メールマガジン配信予約登録

		require_once("$PCMOJPATH/DSPPHP/DSP_MGZDMTRK.php");
		DSP_MGZDMTRK();

	}else if ($SC == 'DSP_MGZDMTRKKAKU') {
	////メールマガジン配信予約登録確認

		require_once("$PCMOJPATH/DSPPHP/DSP_MGZDMTRKKAKU.php");
		DSP_MGZDMTRKKAKU();


	}else if ($SC == 'DSP_MGZDMTRKOK') {
	////メールマガジン配信予約登録完了

		require_once("$PCMOJPATH/DSPPHP/DSP_MGZDMTRKOK.php");
		DSP_MGZDMTRKOK();

	}else if ($SC == 'DSP_MGZDMTRKDELOK') {
	////メールマガジン配信予約登録完了

		require_once("$PCMOJPATH/DSPPHP/DSP_MGZDMTRKDELOK.php");
		DSP_MGZDMTRKDELOK();


	//メール一斉発信ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_MAILHASSIN') {
	//メール登録画面表示


		require_once("$PCMOJPATH/DSPPHP/DSP_MAILHASSIN.php");
		DSP_MAILHASSIN();


	}else if ($SC == 'DSP_MAILHASSINOK') {
	//メール発信結果画面表示


		require_once("$PCMOJPATH/DSPPHP/DSP_MAILHASSINOK.php");
		DSP_MAILHASSINOK();

	}else if ($SC == 'DSP_MAILHASSINOLDOK') {
	//メール発信結果画面表示


		require_once("$PCMOJPATH/DSPPHP/DSP_MAILHASSINOLDOK.php");
		DSP_MAILHASSINOLDOK();



	//ＡＮＭ管理ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_MGZEMAIL') {
	////ＡＮＭメールマガジン購読・解除


		require_once("$PCMOJPATH/DSPPHP/DSP_MGZEMAIL.php");
		DSP_MGZEMAIL();


	//メール一斉発信ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_MGZMAILHASSIN') {
	//メール登録画面表示


		require_once("$PCMOJPATH/DSPPHP/DSP_MGZMAILHASSIN.php");
		DSP_MGZMAILHASSIN();


	}else if ($SC == 'DSP_MGZMAILHASSINOK') {
	//メール発信結果画面表示


		require_once("$PCMOJPATH/DSPPHP/DSP_MGZMAILHASSINOK.php");
		DSP_MGZMAILHASSINOK();



	//スピードくじメール一斉発信ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_SPDMAILHASSIN') {
	//メール登録画面表示


		require_once("$PCMOJPATH/DSPPHP/DSP_SPDMAILHASSIN.php");
		DSP_SPDMAILHASSIN();


	}else if ($SC == 'DSP_SPDMAILHASSINOK') {
	//メール発信結果画面表示


		require_once("$PCMOJPATH/DSPPHP/DSP_SPDMAILHASSINOK.php");
		DSP_SPDMAILHASSINOK();



	//ＡＮＭ管理ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_MEMBKENSAK') {
	////ＡＮＭユーザー検索


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBKENSAK.php");
		DSP_MEMBKENSAK();

	}else if ($SC == 'DSP_MEMBKENSAKOK') {
	////ＡＮＭユーザー検索


		require_once("$PCMOJPATH/DSPPHP/DSP_MEMBKENSAKOK.php");
		DSP_MEMBKENSAKOK();



	//ＡＮＭ広告管理ここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_ADDADCONTENT') {
	////ＡＮＭ広告項目登録


		require_once("$PCMOJPATH/DSPPHP/DSP_ADDADCONTENT.php");
		DSP_ADDADCONTENT();


	}else if ($SC == 'DSP_ADDADCONTENTOK') {
	////ＡＮＭ広告項目登録処理


		require_once("$PCMOJPATH/DSPPHP/DSP_ADDADCONTENTOK.php");
		DSP_ADDADCONTENTOK();



	//問い合わせここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_TOIAWASEOK') {
	////問い合わせ

		require_once("$PCMOJPATH/DSPPHP/DSP_TOIAWASEOK.php");
		DSP_TOIAWASEOK();


	}else if ($SC == 'DSP_SYMEMBROOM') {
	////ＡＮＭ紹介ルーム

		require_once("$PCMOJPATH/DSPPHP/DSP_SYMEMBROOM.php");
		DSP_SYMEMBROOM();








	//ＡＮＭメンテナンスここから////////////////////////////////////////////////////////////////////////////////
	}else if ($SC == 'DSP_SYSOSTS') {
	////ＡＮＭオーダーステータス項目登録


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSOSTS.php");
		DSP_SYSOSTS();


	}else if ($SC == 'DSP_SYSOSTSOK') {
	////ＡＮＭオーダーステータス項目登録処理


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSOSTSOK.php");
		DSP_SYSOSTSOK();


	}else if ($SC == 'DSP_SYSSEX') {
	////ＡＮＭ性別項目登録


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSSEX.php");
		DSP_SYSSEX();


	}else if ($SC == 'DSP_SYSSEXOK') {
	////ＡＮＭ性別項目登録処理


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSSEXOK.php");
		DSP_SYSSEXOK();

	}else if ($SC == 'DSP_SYSSYOKU') {
	////ＡＮＭ職業項目登録


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSSYOKU.php");
		DSP_SYSSYOKU();


	}else if ($SC == 'DSP_SYSSYOKUOK') {
	////ＡＮＭ職業項目登録処理


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSSYOKUOK.php");
		DSP_SYSSYOKUOK();


	}else if ($SC == 'DSP_SYSNENDAI') {
	////ＡＮＭ年代項目登録


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSNENDAI.php");
		DSP_SYSNENDAI();


	}else if ($SC == 'DSP_SYSNENDAIOK') {
	////ＡＮＭ年代項目登録処理


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSNENDAIOK.php");
		DSP_SYSNENDAIOK();


	}else if ($SC == 'DSP_SYSBRD') {
	////ＡＮＭ血液型項目登録


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSBRD.php");
		DSP_SYSBRD();


	}else if ($SC == 'DSP_SYSBRDOK') {
	////ＡＮＭ血液型項目登録処理


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSBRDOK.php");
		DSP_SYSBRDOK();


	}else if ($SC == 'DSP_SYSJANRU') {
	////ＡＮＭジャンル項目登録


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSJANRU.php");
		DSP_SYSJANRU();


	}else if ($SC == 'DSP_SYSJANRUOK') {
	////ＡＮＭジャンル項目登録処理


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSJANRUOK.php");
		DSP_SYSJANRUOK();


	}else if ($SC == 'DSP_SYSAR') {
	////ＡＮＭエリア項目登録


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSAR.php");
		DSP_SYSAR();


	}else if ($SC == 'DSP_SYSAROK') {
	////ＡＮＭエリア項目登録処理


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSAROK.php");
		DSP_SYSAROK();


	}else if ($SC == 'DSP_SYSADRKEN') {
	////ＡＮＭ都道府県項目登録


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSADRKEN.php");
		DSP_SYSADRKEN();


	}else if ($SC == 'DSP_SYSADRKENOK') {
	////ＡＮＭ都道府県項目登録処理


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSADRKENOK.php");
		DSP_SYSADRKENOK();


	}else if ($SC == 'DSP_SYSJYUSYO') {
	////ＡＮＭ市町村郡項目登録


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSJYUSYO.php");
		DSP_SYSJYUSYO();


	}else if ($SC == 'DSP_SYSJYUSYOOK') {
	////ＡＮＭ市町村郡項目登録処理


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSJYUSYOOK.php");
		DSP_SYSJYUSYOOK();



	}else if ($SC == 'DSP_SYSARADRKENJYUSYO') {
	////ＡＮＭエリア・都道府県・市町村郡のリンク項目登録


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSARADRKENJYUSYO.php");
		DSP_SYSARADRKENJYUSYO();


	}else if ($SC == 'DSP_SYSARADRKENJYUSYOOK') {
	////ＡＮＭエリア・都道府県・市町村郡のリンク項目登録処理


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSARADRKENJYUSYOOK.php");
		DSP_SYSARADRKENJYUSYOOK();



	}else if ($SC == 'DSP_SYSYEAR') {
	////ＡＮＭ西暦年項目登録


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSYEAR.php");
		DSP_SYSYEAR();

	}else if ($SC == 'DSP_SYSYEAROK') {
	////ＡＮＭ西暦年項目登録処理



		require_once("$PCMOJPATH/DSPPHP/DSP_SYSYEAROK.php");
		DSP_SYSYEAROK();


	}else if ($SC == 'DSP_SYSMONTH') {
	////ＡＮＭ月項目登録


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSMONTH.php");
		DSP_SYSMONTH();


	}else if ($SC == 'DSP_SYSMONTHOK') {
	////ＡＮＭ月項目登録処理


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSMONTHOK.php");
		DSP_SYSMONTHOK();


	}else if ($SC == 'DSP_SYSDAY') {
	////ＡＮＭ日項目登録


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSDAY.php");
		DSP_SYSDAY();


	}else if ($SC == 'DSP_SYSDAYOK') {
	////ＡＮＭ日項目登録処理


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSDAYOK.php");
		DSP_SYSDAYOK();


	}else if ($SC == 'DSP_SYSMF') {
	////ＯＰＴ宛名不明メールアドレスデータインポート処理


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSMF.php");
		DSP_SYSMF();

	}else if ($SC == 'DSP_SYSFREEMF') {
	////ＯＰＴ宛名不明メールアドレスデータインポート処理


		require_once("$PCMOJPATH/DSPPHP/DSP_SYSFREEMF.php");
		DSP_SYSFREEMF();


	}else if ($SC == 'BAT_NEWMEMBTRKOK') {
	////ＯＰＴ宛名不明メールアドレスデータインポート処理


		require_once("$PCMOJPATH/DSPPHP/BAT_NEWMEMBTRKOK.php");
		BAT_NEWMEMBTRKOK();

	//該当なしシステムエラーここから////////////////////////////////////////////////////////////////////////////////
	}else{
		//echo "Content-type: text/html\n\n";
		echo "<HTML>\n";
		echo "<HEAD>\n";
		echo "<TITLE>エラー</TITLE>\n";
		echo "</HEAD>\n";
		echo "<body text=//FFFFFF >\n";
		echo "システムエラー発生！！\n";
		echo "</body>\n";
		echo "</HTML>\n";


	}


}

?>
