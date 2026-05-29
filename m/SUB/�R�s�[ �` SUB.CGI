#!/usr/local/bin/perl
##########################################
#  フォームから値を取得し変数にセットする  1999.10.16
#
#	引数 IN   フォームから送られてきたデータ(POST)
#	引数 OUT  一覧変数
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub GET_ANMFORM {

	$ActionCD = '';
	$AC = '';
	$Ar = '';
	$Nextsc = '';
	$MailID = '';
	$MembID = '';
	$OyamembID = '';
	$Email = '';
	$Hno = '';
	$Hname = '';
	$Pass = '';
	$Ybnno = '';
	$Birthdaynen = '';
	$Imode = '';
	$XNkyymd = '';
	$XNkytim = '';
	$Melmagx = '';
	$Maxseq = '';
	$Maxseq2 = '';
	$Maxseq3 = '';
	$Maxseq4 = '';
	$Maxseq5 = '';
	$Maxseq6 = '';
	$Maxseq7 = '';
	$Maxseq8 = '';
	$Maxseq9 = '';
	$Maxseq10 = '';
	$Maxseq11 = '';
	$Maxseq12 = '';
	$Maxseq13 = '';
	$Maxseq14 = '';
	$Maxseq15 = '';
	$Maxseq16 = '';
	$Maxseq17 = '';

	$Maxseq22 = '';
	$Maxseq23 = '';
	$Maxseq24 = '';
	$Sjyoken1 = '';
	$Sjyoken2 = '';
	$Kiyakuok = '';
	$NetID = '';
	$SexID = '';
	$Sexnam = '';
	$Sexnam2 = '';
	$Sexnam3 = '';
	$BrdID = '';
	$Brdnam = '';
	$SyokuID = '';
	$Syokunam = '';
	$ArID = '';
	$Arnam = '';
	$AdrkenID = '';
	$Adrkennam = '';
	$JyusyoID = '';
	$Jyusyonam = '';
	$NendaiID = '';
	$Nendainam = '';
	$JanruID = '';
	$Janrunam = '';
	$KoseiID = '';
	$Koseinam = '';
	$Vp = '';
	$Kingaku = '';
	$Dmsubject = '';
	$Mailtitle = '';
	$Mailnaiyo = '';
	$Mailfrom = '';
	$Mailemailhname = '';
	$OderID = '';
	$Odersts = '';
	$Oderstsjname = '';
	$Oderstsename = '';
	$YearID = '';
	$Yearnam = '';
	$MonthID = '';
	$Monthnam = '';
	$DayID = '';
	$Daynam = '';
	$SYearID = '';
	$SYearnam = '';
	$SMonthID = '';
	$SMonthnam = '';
	$SDayID = '';
	$SDaynam = '';
	$EYearID = '';
	$EYearnam = '';
	$EMonthID = '';
	$EMonthnam = '';
	$EDayID = '';
	$EDaynam = '';
	$RankID = '';
	$Ranknam = '';
	$SHour = '';
	$SMin = '';
	$SSec = '';
	$EHour = '';
	$EMin = '';
	$ESec = '';
	$MailtypeID = '';
	$Mailtypenam = '';
	$MonsyuID = '';
	$MakmembID = '';
	$DtjanruID = '';
	$Dtjanrunam = '';

	$MgzID = '';
	$Melmagnam = '';
	$Simei = '';
	$Hksyuki = '';
	$Bigmsg = '';
	$Mgzimg = '';
	$Mgzset = '';
	$Hksyuki = '';
	$Url = '';
	$Hkmon = '';
	$Hktue = '';
	$Hkweb = '';
	$Hkthu = '';
	$Hkfri = '';
	$Hksat = '';
	$Hksun = '';

	$AdjanruID = '';
	$Adjanrunam = '';

	$AdcontID = '';
	$Adcontnam = '';

	$UmaID = '';
	$Umanam = '';
	$Umawin = '';
	$UmatypeID = '';
	$Umatypenam = '';
	$UmalvID = '';
	$Umalvnam = '';
	$UmaID2 = '';
	$WezID = '';
	$Weznam = '';
	$BabID = '';
	$Babnam = '';
	$KyoriID = '';
	$Kyorinam = '';
	$Keibanam = '';
	$KeibalaceID = '';
	$UmaconID = '';
	$Umaconnam = '';
	$Umajyuni = '';
	$Umasou = '';
	$Umakitaisu = '';
	$Umakitaioz = '';
	$Umakitaioz2 = '';
	$Umakitaigp = '';
	$Umasouplus = '';

	$UID = '';

	$Fidkitaigp = '';

	$age = '';

	#アクションコード
	@Fields = ('Action');
	foreach (@Fields) {
	$ActionCD = $in{$_};
	}


	#アクションコード
	@Fields = ('AC');
	foreach (@Fields) {
	$AC = $in{$_};
	}

	#エリアコード
	@Fields = ('AR');
	foreach (@Fields) {
	$Ar = $in{$_};
	}


	#次のサブルーチン
	#これは、別ページにジャンプしてＣＧＩの引数を見れないようにします。
	@Fields = ('NEXTSC');
	foreach (@Fields) {
	$Nextsc = $in{$_};
	}

	#メールＩＤ
	@Fields = ('MAILID');
	foreach (@Fields) {
	$MailID = $in{$_};
	}


	#ユーザーＩＤ
	@Fields = ('MEMBID');
	foreach (@Fields) {
	$MembID = $in{$_};
	}

	#ユーザーＩＤ
	@Fields = ('OYAMEMBID');
	foreach (@Fields) {
	$OyamembID = $in{$_};
	}


	#ＥＭＡＩＬ
	@Fields = ('EMAIL');
	foreach (@Fields) {
	$Email = $in{$_};
	}

	#携帯ＥＭＡＩＬ
	@Fields = ('HNO');
	foreach (@Fields) {
	$Hno = $in{$_};
	}

	#ハンドル名
	@Fields = ('HNAME');
	foreach (@Fields) {
	$Hname = $in{$_};
	}

	#パスワード
	@Fields = ('PASS');
	foreach (@Fields) {
	$Pass = $in{$_};
	}

	#郵便番号
	@Fields = ('YBNNO');
	foreach (@Fields) {
	$Ybnno = $in{$_};
	}

	#生年月日西暦
	@Fields = ('BIRTHDAYNEN');
	foreach (@Fields) {
	$Birthdaynen = $in{$_};
	}


	#携帯モード
	@Fields = ('IMODE');
	foreach (@Fields) {
	$Imode = $in{$_};
	}



	#入会日付
	@Fields = ('NYMD');
	foreach (@Fields) {
	$XNkyymd = $in{$_};
	}

	#入会時刻
	@Fields = ('NTIM');
	foreach (@Fields) {
	$XNkytim = $in{$_};
	}




	#めるまが５行広告
	@Fields = ('MELMAGX');
	foreach (@Fields) {
	$Melmagx = $in{$_};
	}


	#MAX
	@Fields = ('MAXSEQ');
	foreach (@Fields) {
	$Maxseq = $in{$_};
	}

	@Fields = ('MAXSEQ2');
	foreach (@Fields) {
	$Maxseq2 = $in{$_};
	}

	@Fields = ('MAXSEQ3');
	foreach (@Fields) {
	$Maxseq3 = $in{$_};
	}

	@Fields = ('MAXSEQ4');
	foreach (@Fields) {
	$Maxseq4 = $in{$_};
	}

	@Fields = ('MAXSEQ5');
	foreach (@Fields) {
	$Maxseq5 = $in{$_};
	}

	@Fields = ('MAXSEQ6');
	foreach (@Fields) {
	$Maxseq6 = $in{$_};
	}

	@Fields = ('MAXSEQ7');
	foreach (@Fields) {
	$Maxseq7 = $in{$_};
	}

	@Fields = ('MAXSEQ8');
	foreach (@Fields) {
	$Maxseq8 = $in{$_};
	}

	@Fields = ('MAXSEQ9');
	foreach (@Fields) {
	$Maxseq9 = $in{$_};
	}

	@Fields = ('MAXSEQ10');
	foreach (@Fields) {
	$Maxseq10 = $in{$_};
	}

	@Fields = ('MAXSEQ11');
	foreach (@Fields) {
	$Maxseq11 = $in{$_};
	}

	@Fields = ('MAXSEQ12');
	foreach (@Fields) {
	$Maxseq12 = $in{$_};
	}

	@Fields = ('MAXSEQ13');
	foreach (@Fields) {
	$Maxseq13 = $in{$_};
	}

	@Fields = ('MAXSEQ14');
	foreach (@Fields) {
	$Maxseq14 = $in{$_};
	}

	@Fields = ('MAXSEQ15');
	foreach (@Fields) {
	$Maxseq15 = $in{$_};
	}

	@Fields = ('MAXSEQ16');
	foreach (@Fields) {
	$Maxseq16 = $in{$_};
	}

	@Fields = ('MAXSEQ17');
	foreach (@Fields) {
	$Maxseq17 = $in{$_};
	}

	@Fields = ('MAXSEQ22');
	foreach (@Fields) {
	$Maxseq22 = $in{$_};
	}

	@Fields = ('MAXSEQ23');
	foreach (@Fields) {
	$Maxseq23 = $in{$_};
	}

	@Fields = ('MAXSEQ24');
	foreach (@Fields) {
	$Maxseq24 = $in{$_};
	}


	#ソート条件１
	@Fields = ('SJYOKEN1');
	foreach (@Fields) {
	$Sjyoken1 = $in{$_};
	}

	#ソート条件２
	@Fields = ('SJYOKEN2');
	foreach (@Fields) {
	$Sjyoken2 = $in{$_};
	}


	#規約オプションボタン
	@Fields = ('KIYAKUOK');
	foreach (@Fields) {
	$Kiyakuok = $in{$_};
	}


	#媒体ＩＤ
	@Fields = ('NETID');
	foreach (@Fields) {
	$NetID = $in{$_};
	}





	##メッセージメンテナンス関連#########################


	@Fields = ('SEXID');
	foreach (@Fields) {
	$SexID = $in{$_};
	}

	@Fields = ('SEXNAM');
	foreach (@Fields) {
	$Sexnam = $in{$_};
	}

	@Fields = ('SEXNAM2');
	foreach (@Fields) {
	$Sexnam2 = $in{$_};
	}

	@Fields = ('SEXNAM3');
	foreach (@Fields) {
	$Sexnam3 = $in{$_};
	}


	@Fields = ('BRDID');
	foreach (@Fields) {
	$BrdID = $in{$_};
	}

	@Fields = ('BRDNAM');
	foreach (@Fields) {
	$Brdnam = $in{$_};
	}

	@Fields = ('SYOKUID');
	foreach (@Fields) {
	$SyokuID = $in{$_};
	}

	@Fields = ('SYOKUNAM');
	foreach (@Fields) {
	$Syokunam = $in{$_};
	}


	@Fields = ('ARID');
	foreach (@Fields) {
	$ArID = $in{$_};
	}

	@Fields = ('ARNAM');
	foreach (@Fields) {
	$Arnam = $in{$_};
	}


	@Fields = ('ADRKENID');
	foreach (@Fields) {
	$AdrkenID = $in{$_};
	}

	@Fields = ('ADRKENNAM');
	foreach (@Fields) {
	$Adrkennam = $in{$_};
	}


	@Fields = ('JYUSYOID');
	foreach (@Fields) {
	$JyusyoID = $in{$_};
	}

	@Fields = ('JYUSYONAM');
	foreach (@Fields) {
	$Jyusyonam = $in{$_};
	}


	@Fields = ('NENDAIID');
	foreach (@Fields) {
	$NendaiID = $in{$_};
	}

	@Fields = ('NENDAINAM');
	foreach (@Fields) {
	$Nendainam = $in{$_};
	}

	@Fields = ('JANRUID');
	foreach (@Fields) {
	$JanruID = $in{$_};
	}

	@Fields = ('JANRUNAM');
	foreach (@Fields) {
	$Janrunam = $in{$_};
	}

	@Fields = ('KOSEIID');
	foreach (@Fields) {
	$KoseiID = $in{$_};
	}

	@Fields = ('KOSEINAM');
	foreach (@Fields) {
	$Koseinam = $in{$_};
	}



	#ポイント
	@Fields = ('VP');
	foreach (@Fields) {
	$Vp = $in{$_};
	}

	#金額
	@Fields = ('KINGAKU');
	foreach (@Fields) {
	$Kingaku = $in{$_};
	}






	#ＤＭのタイトル
	@Fields = ('DMSUBJECT');
	foreach (@Fields) {
	$Dmsubject = $in{$_};
	}



	#メール一斉発信

	#MAILTITLE
	@Fields = ('MAILTITLE');
	foreach (@Fields) {
	$Mailtitle = $in{$_};
	}

	#MAILNAIYO
	@Fields = ('MAILNAIYO');
	foreach (@Fields) {
	$Mailnaiyo = $in{$_};
	}

	@Fields = ('MAILFROM');
	foreach (@Fields) {
	$Mailfrom = $in{$_};
	}

	@Fields = ('MAILEMAILHNAME');
	foreach (@Fields) {
	$Mailemailhname = $in{$_};
	}


	#オーダーＩＤ
	@Fields = ('ODERID');
	foreach (@Fields) {
	$OderID = $in{$_};
	}


	#オーダーステータス
	@Fields = ('ODERSTS');
	foreach (@Fields) {
	$Odersts = $in{$_};
	}

	#オーダーステータス
	@Fields = ('ODERSTSJNAME');
	foreach (@Fields) {
	$Oderstsjname = $in{$_};
	}

	#オーダーステータス
	@Fields = ('ODERSTSENAME');
	foreach (@Fields) {
	$Oderstsename = $in{$_};
	}



	@Fields = ('YEARID');
	foreach (@Fields) {
	$YearID = $in{$_};
	}

	@Fields = ('YEARNAM');
	foreach (@Fields) {
	$Yearnam = $in{$_};
	}


	@Fields = ('MONTHID');
	foreach (@Fields) {
	$MonthID = $in{$_};
	}

	@Fields = ('MONTHNAM');
	foreach (@Fields) {
	$Monthnam = $in{$_};
	}

	@Fields = ('DAYID');
	foreach (@Fields) {
	$DayID = $in{$_};
	}

	@Fields = ('DAYNAM');
	foreach (@Fields) {
	$Daynam = $in{$_};
	}






	@Fields = ('SYEARID');
	foreach (@Fields) {
	$SYearID = $in{$_};
	}

	@Fields = ('SYEARNAM');
	foreach (@Fields) {
	$SYearnam = $in{$_};
	}

	@Fields = ('SMONTHID');
	foreach (@Fields) {
	$SMonthID = $in{$_};
	}

	@Fields = ('SMONTHNAM');
	foreach (@Fields) {
	$SMonthnam = $in{$_};
	}

	@Fields = ('SDAYID');
	foreach (@Fields) {
	$SDayID = $in{$_};
	}

	@Fields = ('SDAYNAM');
	foreach (@Fields) {
	$SDaynam = $in{$_};
	}

	@Fields = ('EYEARID');
	foreach (@Fields) {
	$EYearID = $in{$_};
	}

	@Fields = ('EYEARNAM');
	foreach (@Fields) {
	$EYearnam = $in{$_};
	}

	@Fields = ('EMONTHID');
	foreach (@Fields) {
	$EMonthID = $in{$_};
	}

	@Fields = ('EMONTHNAM');
	foreach (@Fields) {
	$EMonthnam = $in{$_};
	}

	@Fields = ('EDAYID');
	foreach (@Fields) {
	$EDayID = $in{$_};
	}

	@Fields = ('EDAYNAM');
	foreach (@Fields) {
	$EDaynam = $in{$_};
	}

	@Fields = ('RANKID');
	foreach (@Fields) {
	$RankID = $in{$_};
	}

	@Fields = ('RANKNAM');
	foreach (@Fields) {
	$Ranknam = $in{$_};
	}

	@Fields = ('SHOUR');
	foreach (@Fields) {
	$SHour = $in{$_};
	}

	@Fields = ('SMIN');
	foreach (@Fields) {
	$SMin = $in{$_};
	}

	@Fields = ('SSEC');
	foreach (@Fields) {
	$SSec = $in{$_};
	}

	@Fields = ('EHOUR');
	foreach (@Fields) {
	$EHour = $in{$_};
	}

	@Fields = ('EMIN');
	foreach (@Fields) {
	$EMin = $in{$_};
	}

	@Fields = ('ESEC');
	foreach (@Fields) {
	$ESec = $in{$_};
	}

	@Fields = ('MAILTYPEID');
	foreach (@Fields) {
	$MailtypeID = $in{$_};
	}

	@Fields = ('MAILTYPENAM');
	foreach (@Fields) {
	$Mailtypenam = $in{$_};
	}


	#問題集ＩＤ
	@Fields = ('MONSYUID');
	foreach (@Fields) {
	$MonsyuID = $in{$_};
	}

	#作成者メンバーＩＤ
	@Fields = ('MAKMEMBID');
	foreach (@Fields) {
	$MakmembID = $in{$_};
	}

	@Fields = ('DTJANRUID');
	foreach (@Fields) {
	$DtjanruID = $in{$_};
	}

	@Fields = ('DTJANRUNAM');
	foreach (@Fields) {
	$Dtjanrunam = $in{$_};
	}

	#マガジンＩＤ
	@Fields = ('MGZID');
	foreach (@Fields) {
	$MgzID = $in{$_};
	}

	#めるまが名
	@Fields = ('MELMAGNAM');
	foreach (@Fields) {
	$Melmagnam = $in{$_};
	}

	#氏名
	@Fields = ('SIMEI');
	foreach (@Fields) {
	$Simei = $in{$_};
	}

	#発行周期備考
	@Fields = ('HKSYUKI');
	foreach (@Fields) {
	$Hksyuki = $in{$_};
	}

	#めるまが強調メッセージ
	@Fields = ('BIGMSG');
	foreach (@Fields) {
	$Bigmsg = $in{$_};
	}

	#オリジナル懸賞の場合は、イメージ
	@Fields = ('MGZIMG');
	foreach (@Fields) {
	$Mgzimg = $in{$_};
	}

	#オリジナル懸賞の場合は、説明
	@Fields = ('MGZSET');
	foreach (@Fields) {
	$Mgzset = $in{$_};
	}

	#オリジナル懸賞の場合は、説明
	@Fields = ('HKSYUKI');
	foreach (@Fields) {
	$Hksyuki = $in{$_};
	}

	#ＵＲＬ
	@Fields = ('URL');
	foreach (@Fields) {
	$Url = $in{$_};
	}

	#発行周期チェックボックス
	#月曜日
	@Fields = ('HKMON');
	foreach (@Fields) {
	$Hkmon = $in{$_};
	}
	#火曜日
	@Fields = ('HKTUE');
	foreach (@Fields) {
	$Hktue = $in{$_};
	}
	#水曜日
	@Fields = ('HKWEB');
	foreach (@Fields) {
	$Hkweb = $in{$_};
	}
	#木曜日
	@Fields = ('HKTHU');
	foreach (@Fields) {
	$Hkthu = $in{$_};
	}
	#金曜日
	@Fields = ('HKFRI');
	foreach (@Fields) {
	$Hkfri = $in{$_};
	}
	#土曜日
	@Fields = ('HKSAT');
	foreach (@Fields) {
	$Hksat = $in{$_};
	}
	#日曜日
	@Fields = ('HKSUN');
	foreach (@Fields) {
	$Hksun = $in{$_};
	}

	@Fields = ('ADJANRUID');
	foreach (@Fields) {
	$AdjanruID = $in{$_};
	}

	@Fields = ('ADJANRUNAM');
	foreach (@Fields) {
	$Adjanrunam = $in{$_};
	}

	@Fields = ('ADCONTID');
	foreach (@Fields) {
	$AdcontID = $in{$_};
	}

	@Fields = ('ADCONTNAM');
	foreach (@Fields) {
	$Adcontnam = $in{$_};
	}


#競馬伝
	@Fields = ('UMAID');
	foreach (@Fields) {
	$UmaID = $in{$_};
	}

	@Fields = ('UMANAM');
	foreach (@Fields) {
	$Umanam = $in{$_};
	}

	@Fields = ('UMAWIN');
	foreach (@Fields) {
	$Umawin = $in{$_};
	}

	@Fields = ('UMATYPEID');
	foreach (@Fields) {
	$UmatypeID = $in{$_};
	}

	@Fields = ('UMATYPENAM');
	foreach (@Fields) {
	$Umatypenam = $in{$_};
	}

	@Fields = ('UMALVID');
	foreach (@Fields) {
	$UmalvID = $in{$_};
	}

	@Fields = ('UMALVNAM');
	foreach (@Fields) {
	$Umalvnam = $in{$_};
	}

	@Fields = ('UMAID2');
	foreach (@Fields) {
	$UmaID2 = $in{$_};
	}

	@Fields = ('WEZID');
	foreach (@Fields) {
	$WezID = $in{$_};
	}

	@Fields = ('WEZNAM');
	foreach (@Fields) {
	$Weznam = $in{$_};
	}

	@Fields = ('BABID');
	foreach (@Fields) {
	$BabID = $in{$_};
	}

	@Fields = ('BABNAM');
	foreach (@Fields) {
	$Babnam = $in{$_};
	}

	@Fields = ('KYORIID');
	foreach (@Fields) {
	$KyoriID = $in{$_};
	}

	@Fields = ('KYORINAM');
	foreach (@Fields) {
	$Kyorinam = $in{$_};
	}

	@Fields = ('KEIBANAM');
	foreach (@Fields) {
	$Keibanam = $in{$_};
	}

	@Fields = ('KEIBALACEID');
	foreach (@Fields) {
	$KeibalaceID = $in{$_};
	}

	@Fields = ('UMACONID');
	foreach (@Fields) {
	$UmaconID = $in{$_};
	}

	@Fields = ('UMACONNAM');
	foreach (@Fields) {
	$Umaconnam = $in{$_};
	}

	@Fields = ('UMAJYUNI');
	foreach (@Fields) {
	$Umajyuni = $in{$_};
	}

	@Fields = ('UMASOU');
	foreach (@Fields) {
	$Umasou = $in{$_};
	}

	@Fields = ('UMAKITAISU');
	foreach (@Fields) {
	$Umakitaisu = $in{$_};
	}

	@Fields = ('UMAKITAIOZ');
	foreach (@Fields) {
	$Umakitaioz = $in{$_};
	}

	@Fields = ('UMAKITAIOZ2');
	foreach (@Fields) {
	$Umakitaioz2 = $in{$_};
	}

	@Fields = ('UMAKITAIGP');
	foreach (@Fields) {
	$Umakitaigp = $in{$_};
	}

	@Fields = ('UMASOUPLUS');
	foreach (@Fields) {
	$Umasouplus = $in{$_};
	}

	#ＵＲＬＩＤ（懸賞メンバーＩＤの０カット版）
	@Fields = ('UID');
	foreach (@Fields) {
	$UID = $in{$_};
	}

	@Fields = ('FIDKITAIGP');
	foreach (@Fields) {
	$Fidkitaigp = $in{$_};
	}

	@Fields = ('age');
	foreach (@Fields) {
	$age = $in{$_};
	}

	if (length($OyamembID)eq 0) {

		#アナグラムメンバーＩＤ
		@Fields = ('o');
		foreach (@Fields) {
		$OyamembID = $in{$_};
		}

	}


	if (length($NetID)eq 0) {

		#アナグラムメンバーＩＤ
		@Fields = ('n');
		foreach (@Fields) {
		$NetID = $in{$_};
		}

	}



	if (length($MembID)eq 0) {

		#アナグラムメンバーＩＤ
		@Fields = ('as');
		foreach (@Fields) {
		$MembID = $in{$_};
		}

	}


	if (length($UID)eq 0) {

		#アナグラムメンバーＩＤ
		@Fields = ('u');
		foreach (@Fields) {
		$UID = $in{$_};
		}

	}


}

1;




##########################################
#  メンバーＤＢより情報を取得し変数にセットする  1999.10.17
#
#	引数 IN   $PistrMEMBID
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub CHK_ANMMEMB {


	$InputErrMsg3="";
	#メンバーＩＤのチェック
	#SQL_CHK_6010_MEMBID();
	SQL_CHK_6010_MEMBIDNKYYMDNKYTIM();
	if ($intRet eq 0){
	#メンバー該当なし
		$InputErrMsg1 = "ユーザーIDが見つかりません。";
		$InputErrMsg2 = "<br>※入力されたユーザーIDは登録されていないようです。";
		#$InputErrMsg3 = "D-UPのユーザーIDは８桁の英数字です。メールアドレス等を入力されていませんか？";
		DSP_INPUTERRMSG();
	}

	$ref = $sth->fetchrow_hashref();
       	$Email = $ref->{'EMAIL'};
       	$Hname = $ref->{'HNAME'};
       	$Login = $ref->{'LOGIN'};
       	$Membsts = $ref->{'MEMBSTS'};
       	$Gp = $ref->{'GP'};
       	$Vp = $ref->{'VP'};
       	#$AdrkenID = $ref->{'ADRKENID'};
       	$Imode = $ref->{'IMODE'};
       	#$SexID = $ref->{'SEXID'};

}
1;



##########################################
#  メンバーＤＢより情報を取得し変数にセットする  1999.10.17
#
#	引数 IN   $PistrMEMBID
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub CHK_MAILMEMB {


	$InputErrMsg3="";
	#メンバーＩＤのチェック
	#SQL_CHK_6610_KENMEMBID();
	SQL_CHK_6630_INMEMBIDNKYYMDNKYTIM();
	if ($intRet eq 0){
	#メンバー該当なし
		$InputErrMsg1 = "IDが見つかりません。";
		$InputErrMsg2 = "※入力されたIDは登録されていないようです。";
		#$InputErrMsg3 = "D-UPのユーザーIDは８桁の英数字です。メールアドレス等を入力されていませんか？";
		DSP_INPUTERRMSG();
	}

	$ref = $sth->fetchrow_hashref();
       	$Email = $ref->{'EMAIL'};
       	$Simei = $ref->{'SIMEI'};
       	$Login = $ref->{'LOGIN'};
       	$Inmembsts = $ref->{'INMEMBSTS'};

}
1;


##########################################
#  メンバーが有効でない旨のメッセージを表示する  1999.12.02
#
#	引数 IN   $PistrMEMBSTS メンバーｽﾃｰﾀｽ
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub CHK_ANMMEMBSTSCHK {

	$PistrMEMBSTS = $Membsts;
	
	if ($PistrMEMBSTS eq $PCMEMBSTS_10){
	#有効なとき

	}
	elsif ($PistrMEMBSTS eq $PCMEMBSTS_30){
		$InputErrMsg3 = "";
		$InputErrMsg1 = "メンバー解約済みです。";
		$InputErrMsg2 = "";
		DSP_INPUTERRMSG();
	}
	elsif ($PistrMEMBSTS eq $PCMEMBSTS_40){
		$InputErrMsg3 = "";
		$InputErrMsg1 = "サービス停止中です。";
		$InputErrMsg2 = "";
		DSP_INPUTERRMSG();
	}
	else{
		$InputErrMsg3="";
		$InputErrMsg1 = "不正なオペレーションが実行されています。";
		$InputErrMsg2 = "管理者にも警告を発行しました。";
		DSP_INPUTERRMSG();
	}
}
1;



##########################################
#  エラーメッセージを印字する  1999.10.16
#
#	引数 IN   $InputErrMsg1,$InputErrMsg2,$InputErrMsg3
#	引数 OUT  なし
#	
#	備考	エラーメッセージを印字
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_INPUTERRMSG {

	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "\n";
	print "<head>\n";
	#print "<meta http-equiv=\"Content-Language\" content=\"ja\">\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=shift_jis\">\n";
	#print "<meta name=\"GENERATOR\" content=\"Microsoft FrontPage 4.0\">\n";
	#print "<meta name=\"ProgId\" content=\"FrontPage.Editor.Document\">\n";
	print "<title>エラー</title>\n";
	print "</head>\n";
	print "\n";
	print "<body>\n";
	print "\n";
	print "<div align=\"center\">\n";
	print "  <center>\n";
	print "  <table border=\"1\" width=\"600\" bordercolor=\"6666FF\" bordercolordark=\"6666FF\" bordercolorlight=\"6666FF\" bgcolor=\"6666FF\">\n";
	print "    <tr>\n";
	print "      <td width=\"100%\">　\n";
	print "        <p align=\"center\">　</p>\n";
	print "  </center> \n";
	print "      <p align=\"center\"><font color=\"#FFFFFF\" face=\"ＭＳ Ｐゴシック\" size=\"4\"><b>エラーメッセージ</b></font><font size=\"4\" face=\"ＭＳ Ｐゴシック\"><br>\n";
	print "      </font></p> \n";
	print "  <center>\n";
	print "  <div align=\"center\">\n";
	print "    <center> \n";
	print "        <table border=\"0\" width=\"100%\">\n";
	print "          <tr>\n";
	print "            <td width=\"100%\">\n";
	print "              <p align=\"center\"><font color=\"#FFFFFF\" size=\"3\"><b>$InputErrMsg1$InputErrMsg2$InputErrMsg3</b></font></td>\n";
	print "          </tr>\n";
	print "        </table>\n";
	print "    </center>\n";
	print "  </div>\n";
	print "  </center> \n";
	print "      <p align=\"center\"><input type=\"button\" value=\"戻る\" name=\"B1\"  onClick=history.go(-1)></p> \n";
	print "        <p align=\"center\">　</p> \n";
	print "        <p>　</td> \n";
	print "    </tr> \n";
	print "  </table> \n";
	print "</div> \n";
	print " \n";
	print "</body> \n";
	print " \n";
	print "</html> \n";


	
	exit;

}
1;

##########################################
#  エラーメッセージを印字する  1999.10.16
#
#	引数 IN   $InputErrMsg1,$InputErrMsg2,$InputErrMsg3
#	引数 OUT  なし
#	
#	備考	エラーメッセージを印字
#  			i2create
#  			Makoto.Tsurumaru
##########################################
sub ISD_INPUTERRMSG {

	print "Content-type: text/html\n\n";

	print "<html>\n";
	print "\n";
	print "<head>\n";
	print "<meta http-equiv=\"Content-Language\" content=\"ja\">\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=shift_jis\">\n";
	print "<meta name=\"GENERATOR\" content=\"Microsoft FrontPage 4.0\">\n";
	print "<meta name=\"ProgId\" content=\"FrontPage.Editor.Document\">\n";
	print "<title>Requestem</title>\n";
	print "</head>\n";
	print "\n";
	print "<body>\n";
	print "\n";
	print "<div align=\"center\">\n";
	print "  <center>\n";
	print "  <table border=\"1\" width=\"600\" >\n";
	print "    <tr>\n";
	print "      <td width=\"100%\">　\n";
	print "        <p align=\"center\">　</p>\n";
	print "  </center> \n";
	print "      <p align=\"center\"><font color=\"#FFFFFF\" face=\"ＭＳ Ｐゴシック\" size=\"4\">エラーメッセージ</font><font size=\"4\" face=\"ＭＳ Ｐゴシック\"><br>\n";
	print "      </font></p> \n";
	print "  <center>\n";
	print "  <div align=\"center\">\n";
	print "    <center> \n";
	print "        <table border=\"0\" width=\"100%\">\n";
	print "          <tr>\n";
	print "            <td width=\"100%\">\n";
	print "              <p align=\"center\"><font color=\"#FFFFFF\" size=\"3\">$InputErrMsg1$InputErrMsg2$InputErrMsg3</font></td>\n";
	print "          </tr>\n";
	print "        </table>\n";
	print "    </center>\n";
	print "  </div>\n";
	print "  </center> \n";
	#print "      <p align=\"center\"><input type=\"button\" value=\"戻る\" name=\"B1\"  onClick=history.go(-1)></p> \n";
	#print "        <p align=\"center\">　</p> \n";
	print "        <p>　</td> \n";
	print "    </tr> \n";
	print "  </table> \n";
	print "</div> \n";
	print " \n";
	print "</body> \n";
	print " \n";
	print "</html> \n";


	
	exit;

}
1;



##########################################
#  工事中メッセージを印字する  1999.11.30
#
#	引数 IN   $InputErrMsg1,$InputErrMsg2,$InputErrMsg3
#	引数 OUT  なし
#	
#	備考	工事中メッセージを印字
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_CREATEMSG {
	print "Content-type: text/html\n\n";

	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>工事中</TITLE>\n";
	print "<SCRIPT language=JavaScript>\n";
	print "<!--\n";
	print "function doIt(stcall,act)\n";
	print "{\n";
	print "	document.Form.Action.value = act;\n";
	print "	document.Form.SC.value = stcall;\n";
	print "	document.Form.submit();\n";
	print "}\n";
	print "//-->\n";
	print "</SCRIPT>\n";
	print "</HEAD>\n";
	print "<body text=#000000  bgcolor=#FFFFFF>\n";
	print "<FORM ACTION=CM.CGI   METHOD = POST NAME=Form>\n";
	print "<INPUT TYPE=hidden NAME=Action>\n";
	print "<INPUT TYPE=hidden NAME=SC >\n";

	print "<table border=0 width =600  bgcolor=#FFFFFF>\n";
	print "<tr><td>\n";
	print "<table border=0 width =600 height=300 >\n";
	print "<tr><td valign=top>\n";
	print "</td>\n";
	print "</tr>\n";
	print "<tr>\n";
	print "<td valign=top>\n";

	print "<table width =300 border=0 >\n";
	print "<tr rowspan=6>\n";
	print "<tr><td>\n";
	print "<h1>\n";
	print "■　工事中情報　■\n";
	print "</h1>\n";
	print "</td></tr>\n";
	print "<tr><td>\n";
	print "<h2>大変、ご迷惑をおかけいたしております。</h2>\n";
	print "<h2>現在、開発中です。</h2>\n";
	print "<h2>どうぞ、ごきたいくださいませ。</h2>\n";
	print "</td></tr>\n";

	print "<tr><td colspan=2>\n";
	print "<p align=center>\n";
	print "<!--\n";
	print "<INPUT TYPE=button NAME=Add VALUE=了解 onClick=doIt('MEMBINS','')>\n";
	print "//-->\n";
	print "</p>\n";
	print "</td></tr>\n";


	print "</tr>\n";
	print "</table>\n";
	print "<br clear= all>\n";

	print "</td>\n";
	print "</tr>\n";
	print "</table>\n";

	print "<HR SIZE=1 color=#000000>\n";

	print "<p align=center> |　戻るには、ブラウザのＢａｃｋで戻ってください。|</p>\n";
	print "</td></tr>\n";
	print "</table>\n";

	print "</body>\n";
	print "</HTML>\n";
	
	exit;

}
1;














##########################################
#  種別の項目を取得する  1999.10.18
#
#	引数 IN   $PiSbtID
#	引数 OUT  $PiSbtname
#	
#	備考	
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub GET_SBTIDMSG {

$PiSbtname='';

	if ($PiSbtID eq '0001'){
		$PiSbtname = "実技";
	}
	elsif ($PiSbtID eq '0002') {
		$PiSbtname = "選択";
	}
	elsif ($PiSbtID eq '0003') {
		$PiSbtname = "資料";
	}
	else {
		$PiSbtname = "無効";
	}
}
1;

##########################################
#  ｽﾃｰﾀｽの項目を取得する  1999.12.02
#
#	引数 IN   $PistrMEMBSTS
#	引数 OUT  $PistrMEMBSTSNAME
#	
#	備考	
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub GET_MEMBSTSMSG {

$PistrMEMBSTSNAME='';

	if ($PistrMEMBSTS eq $PCMEMBSTS_10){
		$PistrMEMBSTSNAME = "有効";
	}
	elsif ($PistrMEMBSTS eq $PCMEMBSTS_30) {
		$PistrMEMBSTSNAME = "解約";
	}
	else {
		$PistrMEMBSTSNAME = "無効";
	}
}
1;




##########################################
#  左側の空白をカットする  2000.01.28
#
#	引数 IN   $PistrTRIMSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_LTRIMSTR {


	$Strs=0;
	$c=0;
	$Trimstr='';
	$Str1='';
	$Str2='';
	$Maxlen=length($PistrTRIMSTR);	
	while(1){

		$c++;
		if ($Maxlen<$c){
			last;
		}
		$Str1=substr($PistrTRIMSTR,$c-1,1);
		if ($Str1 eq ' '  ){
			$Strs++;
		}else{

			$Str1=substr($PistrTRIMSTR,$c-1,2);
			if($Str1 eq '　'){
				$Strs=$Strs+2;
			}else{
				$Trimstr = substr($PistrTRIMSTR,$Strs,$Maxlen);
			}
		}


	}

	$PistrTRIMSTR = $Trimstr;
	
}
1;


##########################################
#  右側の空白をカットする  2000.01.28
#
#	引数 IN   $PistrTRIMSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_RTRIMSTR {


	$Strs=0;
	$Trimstr='';
	$Str1='';
	$Str2='';
	$Maxlen=length($PistrTRIMSTR);	
	$c=$Maxlen;
	while(1){

		$c--;
		if (0>$c){
			last;
		}
		$Str1=substr($PistrTRIMSTR,$c,1);
		if ($Str1 eq ' ' or $Str1 eq '　'){
			$Strs++;
		}else{
			$Str2=substr($PistrTRIMSTR,$c,2);
			if($Str2 eq '　'){
				$Strs=$Strs+2;
			}else{
				$Trimstr = substr($PistrTRIMSTR,0,$Maxlen-$Strs);
			}
		}


	}

	$PistrTRIMSTR = $Trimstr;
	
}
1;


##########################################
#  両端の空白をカットする  2000.01.28
#
#	引数 IN   $PistrTRIMSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_TRIMSTR {

#	COV_LTRIMSTR();
#	COV_RTRIMSTR();

	$R=s/＾\s+/$PistrTRIMSTR/;
	$R=s/\s+$/$PistrTRIMSTR/;

	if ($PistrTRIMSTR eq ' '){
		$PistrTRIMSTR ='';
	}

	
}
1;


##########################################
#  全角英数字を半角英数字に変換する  2000.03.24
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_EIZENTOHANSTR {


	&jcode'tr(*PistrEIZENTOHANSTR,"０-９","0-9");
	&jcode'tr(*PistrEIZENTOHANSTR,"Ａ-Ｚ","A-Z");
	&jcode'tr(*PistrEIZENTOHANSTR,"ａ-ｚ","a-z");

	#$PistrEIZENTOHANSTR=~ s/A/B/ig;

	#print "Content-type: text/html\n\n";
	#print "<HTML>\n";
	#print "<HEAD>\n";
	#print "<TITLE>メインメニュー</TITLE>\n";
	#print "<body>\n";
	#print "ここまで$PistrEIZENTOHANSTR<br>\n";
	#print "ここまで$intRet<br>\n";
	#print "</body>\n";
	#print "</HTML>\n";
	
}
1;


##########################################
#  タグ文字に変換する  2000.03.24
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_TAGSTR {



	$PistrTAGSTR=~ s/&/&amp;/ig;
	$PistrTAGSTR=~ s/"/&quot;/ig;
	$PistrTAGSTR=~ s/</&lt;/ig;
	$PistrTAGSTR=~ s/>/&gt;/ig;
	$PistrTAGSTR=~ s/\n/<br>/ig;


	
}
1;

##########################################
#  タグ文字に変換する  2000.03.24
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_TAGSTR2 {



	$PistrTAGSTR2=~ s/&/&amp;/ig;
	$PistrTAGSTR2=~ s/"/&quot;/ig;
	$PistrTAGSTR2=~ s/</&lt;/ig;
	$PistrTAGSTR2=~ s/>/&gt;/ig;
	$PistrTAGSTR2=~ s/ /&nbsp;/ig;
	$PistrTAGSTR2=~ s/\t/&nbsp;&nbsp;&nbsp;&nbsp;/ig;
	$PistrTAGSTR2=~ s/\n/<br>/ig;


	
}
1;


##########################################
#  シングルクォーテーションを文字列として認識させる  2000.01.31
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_SINGQSTR {

	$PistrSINGQSTR=~ s/\\/\\\\/ig;

	$PistrSINGQSTR=~ s/'/\\'/ig;
	$PistrSINGQSTR=~ s/"/&quot;/ig;
	#$PistrSINGQSTR=~ s/"/&quot;/ig;


	
}
1;


##########################################
#  シングルクォーテーションを文字列として認識させる  2000.01.31
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_SINGQSTR2 {

	$PistrSINGQSTR2=~ s/\\/\\\\/ig;
	$PistrSINGQSTR2=~ s/'/\\'/ig;


	
}
1;


##########################################
#  シングルクォーテーションを文字列として認識させる  2000.01.31
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_SPCSTR {


	$PistrSPCSTR=~ s/ /%20/ig;


	
}
1;



##########################################
#  シングルクォーテーションを文字列として認識させる  2000.01.31
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_TAGBAKESTR {


	$PistrTAGBAKESTR=~ s/&/&amp;/ig;
	$PistrTAGBAKESTR=~ s/</&lt;/ig;
	$PistrTAGBAKESTR=~ s/>/&gt;/ig;
	$PistrTAGBAKESTR=~ s/"/&quot;/ig;


	
}
1;


##########################################
#  タグ文字に変換する  2000.03.24
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_TAGSTR7 {



	$PistrTAGSTR7=~ s/&/&amp;/ig;
	$PistrTAGSTR7=~ s/"/&quot;/ig;
	$PistrTAGSTR7=~ s/</&lt;/ig;
	$PistrTAGSTR7=~ s/>/&gt;/ig;
	$PistrTAGSTR7=~ s/\n/\\n/ig;

	
}
1;




##########################################
#  ダブルクォーテーションをはずす  2000.03.24
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_DQKSTR {



	$PistrDQKSTR=~ s/"//ig;
	$PistrDQKSTR=~ s/\n/<MAKORIN_KAIGYO>/ig;

	
}
1;


##########################################
#  ダブルクォーテーションをはずす  2000.03.24
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考  
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_DQKSTR2 {



	$PistrDQKSTR2=~ s/\n/<MAKORIN_KAIGYO>/ig;

	
}
1;



##########################################
#  シングルクォーテーションを文字列として認識させる  2000.01.31
#
#	引数 IN   $PistrSINGQSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_MELMAGXSTR {

	$PistrMELMAGXSTR =~ s/\\/\\\\/ig;

	$PistrMELMAGXSTR =~ s/'/\\'/ig;
	$PistrMELMAGXSTR =~ s/&/&amp;/ig;
	$PistrMELMAGXSTR =~ s/</&lt;/ig;
	$PistrMELMAGXSTR =~ s/>/&gt;/ig;
	$PistrMELMAGXSTR =~ s/"/&quot;/ig;

	#$PistrMELMAGXSTR =~ s/"/&quot;/ig;


	
}
1;


##########################################
#  数値をカンマ編集する  2000.02.14
#
#	引数 IN   $PistrNUMCONMA 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_NUMCONMA {


	#$PistrNUMCONMA = sprintf("%10.2f",$PistrNUMCONMA);
	#COV_NUMCONMA = 1 while s/(\d)(\d\d\d)(?!\d)/$1,$2/g;

	local($_) = @_;
	1 while s/(.*\d)(\d\d\d)/$1,$2/;
	$_;
	
}
1;



##########################################
#  小数第２位の数値する  2000.01.28
#
#	引数 IN   $PistrTRIMSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_NUMSYO {


	$PistrNUMSYO = sprintf("%10.2f",$PistrNUMSYO);

	
}
1;


##########################################
#  小数以下四捨五入の数値する  2000.02.28
#
#	引数 IN   $PistrTRIMSTR 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_NUMSIYA {


	$PistrNUMSIYA = sprintf("%d",$PistrNUMSIYA);
	
}
1;

##########################################
#  指定した日付と時刻を取得する  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_DATE {


	#指定した時刻を取得する
	($csec,$cmin,$chour,$cmday,$cmon,$cyear,$cwday,$cyday,$cisdst) = gmtime(time + ($PistrADDDATE*24+9)*60*60);
	$cyear += 1900;
	$cyear = substr($cyear+10000,1,4);
	$cmon = substr($cmon+100+1,1,2);
	$cmday = substr($cmday+100,1,2);
	$chour = substr($chour+100,1,2);
	$cmin = substr($cmin+100,1,2);
	$csec = substr($csec+100,1,2);
    	$CTrkymd = $cyear.$cmon.$cmday;
    	$CTrktim = $chour.':'.$cmin.':'.$csec;

}
1;


##########################################
#  指定した日付と時刻を取得する  2000.02.14
#
#	引数 IN   $PistrADDTIME 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_TIME {


	#指定した時刻を取得する
	($csec,$cmin,$chour,$cmday,$cmon,$cyear,$cwday,$cyday,$cisdst) = gmtime(time + ($PistrADDTIME+9)*60*60);
	$cyear += 1900;
	$cyear = substr($cyear+10000,1,4);
	$cmon = substr($cmon+100+1,1,2);
	$cmday = substr($cmday+100,1,2);
	$chour = substr($chour+100,1,2);
	$cmin = substr($cmin+100,1,2);
	$csec = substr($csec+100,1,2);
    	$CTrkymd = $cyear.$cmon.$cmday;
    	$CTrktim = $chour.':'.$cmin.':'.$csec;

}
1;









##########################################
#  数字から暗号キーワードを取得する  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_NUMTOANGO {


	#改行を含む文字列はだめです！
	$Spoint=0;
	$Kseq=0;

	$TLength=length($PistrNUMTOANGO);

	$Numtoango="";
	while(1) {
		$Kseq++;
		$SStr=substr($PistrNUMTOANGO,$Spoint,1);
		$SLength=length($SStr);

		if ($Spoint >= $TLength  ){

			last;
		}

		$Spoint=$Spoint+$SLength;

		#暗号化
		if ($SStr eq '0'){
			$SStr=$PC_ANGO_00;
		}elsif ($SStr eq '1'){
			$SStr=$PC_ANGO_01;
		}elsif ($SStr eq '2'){
			$SStr=$PC_ANGO_02;
		}elsif ($SStr eq '3'){
			$SStr=$PC_ANGO_03;
		}elsif ($SStr eq '4'){
			$SStr=$PC_ANGO_04;
		}elsif ($SStr eq '5'){
			$SStr=$PC_ANGO_05;
		}elsif ($SStr eq '6'){
			$SStr=$PC_ANGO_06;
		}elsif ($SStr eq '7'){
			$SStr=$PC_ANGO_07;
		}elsif ($SStr eq '8'){
			$SStr=$PC_ANGO_08;
		}elsif ($SStr eq '9'){
			$SStr=$PC_ANGO_09;
		}else {
		#失敗
			$SStr='x';
#			exit;
		}
		


		$Numtoango=$Numtoango.$SStr;
	
	}	

	$PistrNUMTOANGO=$Numtoango;

}
1;



##########################################
# 暗号キーワードから数字を取得する  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_ANGOTONUM {


	#改行を含む文字列はだめです！
	$Spoint=0;
	$Kseq=0;

	$TLength=length($PistrANGOTONUM);

	$Angotonum="";
	while(1) {
		$Kseq++;
		$SStr=substr($PistrANGOTONUM,$Spoint,1);
		$SLength=length($SStr);

		if ($Spoint >= $TLength  ){

			last;
		}

		$Spoint=$Spoint+$SLength;

		#複合化
		if ($SStr eq $PC_ANGO_00){
			$SStr='0';
		}elsif ($SStr eq $PC_ANGO_01){
			$SStr='1';
		}elsif ($SStr eq $PC_ANGO_02){
			$SStr='2';
		}elsif ($SStr eq $PC_ANGO_03){
			$SStr='3';
		}elsif ($SStr eq $PC_ANGO_04 or $SStr eq '%'){
			$SStr='4';
		}elsif ($SStr eq $PC_ANGO_05){
			$SStr='5';
		}elsif ($SStr eq $PC_ANGO_06){
			$SStr='6';
		}elsif ($SStr eq $PC_ANGO_07){
			$SStr='7';
		}elsif ($SStr eq $PC_ANGO_08){
			$SStr='8';
		}elsif ($SStr eq $PC_ANGO_09){
			$SStr='9';
		}else {
		#失敗
			$SStr='x';
#			exit;
		}
		


		$Angotonum=$Angotonum.$SStr;
	
	}	

	$PistrANGOTONUM=$Angotonum;

}
1;




##########################################
# ロードアベレージを取得する  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub GET_LOADAVE {




use Shell qw(uptime);
$load_average=uptime;
$ld_ave1='';
$ld_ave=0;


	#ロードアベレージを取得する
	$Kseq=0;
	$Spoint=0;
	$TLength=length($load_average);


	while(1) {
		$Kseq++;
		$SStr=substr($load_average,$Spoint,1);
		$SStr2=substr($load_average,$Spoint,13);
		$SLength=length($SStr);

		if ($Spoint >= $TLength  ){
			last;
		}
		$Spoint=$Spoint+$SLength;



		if ($SStr2 eq 'load average:' ){

			$Spoint=$Spoint+11;
			while(1) {
				$Kseq++;
				if ($Spoint >= $TLength  ){
					last;
				}

				if ($SStr eq ',' ){
					last;
				}
				$Spoint=$Spoint+$SLength;
				$SStr=substr($load_average,$Spoint,1);
				
				$ld_ave1.= $SStr

			}

		}
	
	}	

	$ld_ave = $ld_ave1;
	$ld_ave = $ld_ave + 0;

	#print "ロードアベレージは、$ld_ave です。<br>\n";


}
1;



##########################################
# 接続が込み合っているを表示する  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_IMODECHK {

	$Browservir = $ENV{"HTTP_USER_AGENT"};

	if ( $Browservir =~ /Mozilla/ ) {
	#}else{
#		print "Content-type: text/html\n\n";
#		print "<HTML>\n";
#		print "<HEAD>\n";
#		print "<TITLE>iモードからのみご利用できます。</TITLE>\n";
#		print "<body>\n";
#		print "<center>\n";
#		print "iモード以外の端末（ＰＣ）からのサービスは、受けられません。<br>\n";
#		print "ご了承ください。<br>\n";
#		print "<br>\n";
#		print "<hr>\n";
#		print "<font size=2 color=#FF0000>※ＰＣからご利用したい場合は、<a href=\"$PCHOME_30\">$PCHOME_30</a> からお願いします。</font><br>\n";
#		print "</center>\n";
#		print "</body>\n";
#		print "</HTML>\n";
#		exit;
#
	}


}
1;

##########################################
# 接続が込み合っているを表示する  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_CONNECT {

	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>接続が込み合っています。しばらくおまちください</TITLE>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=shift_jis\">\n";
	print "</HEAD>\n";
	print "<body>\n";
	print "<center>\n";
	print "只今、接続が混雑しています。<br>\n";
	print "もうしばらくして接続してください。<br>\n";
	print "<br>\n";
	print "<hr>\n";
	print "<font size=2 color=#FF0000>※もうしばらくしてブラウザの「更新」ボタンを押していただくと再開が可能\です。</font><br>\n";
	print "</center>\n";
	print "</body>\n";
	print "</HTML>\n";
exit;

}
1;



##########################################
# 接続が込み合っているを表示する  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub DSP_CONNECTM {

	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>ただ今メンテナンス中です。しばらくおまちください</TITLE>\n";
	print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=shift_jis\">\n";
	print "</HEAD>\n";
	print "<body>\n";
	print "<center>\n";
	print "只今、サーバーメンテナンスをしています。<br>\n";
	print "もうしばらくして接続してください。<br>\n";
	print "<br>\n";
	print "<hr>\n";
	print "<font size=2 color=#FF0000>※ご迷惑をおかけいたしております。サーバーのメンテナンスが完了するまでお待ちください。</font><br>\n";
	print "</center>\n";
	print "</body>\n";
	print "</HTML>\n";
exit;

}
1;





##########################################
# Base64エンコード  2000.02.14
#
#	引数 IN   $PistrADDDATE 文字列
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub COV_ENCSUBJECT {
	my($String) = @_;
	&jcode::convert(\$String, "euc");
	my($Base64Table) = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.
	                      'abcdefghijklmnopqrstuvwxyz'.
	                      '0123456789+/';
	my($chunk, $ByteChunk, $PackedByteChunk, $DecimalNum, $EncodedString);
	my($SplitedWord, @SplitedWordList, $i, $Byte, $Buff);
	my($KI) = 0;
	my($KO) = 0;
	my($CharNum) = 0;
	my($CharType) = 0;
	my($LineLength) = 0;
	my($CharEndFlag) = 1;
	if($String =~ /[^a-zA-Z0-9\!\"\#\$\%\&\'\(\)\*\+\,\-\.\/\:\;\<\=\>\?\@\[\/\^\_\~ ]/) {
		$i = 0;
		@SplitedWordList = ();
		while($i < length($String)) {
			$Byte = substr($String, $i, 1);
			if($Byte =~ /[\x8E\xA1-\xFE]/) {
				unless($CharType eq 'K') {$KI ++;}
				$CharType = 'K';
				if($CharEndFlag) {
					$CharEndFlag = 0;
				} else {
					$CharEndFlag = 1;
				}
			} else {
				if($CharType eq 'K') {$KO ++;}
				$CharType = 'A';
				$CharEndFlag = 1;
			}
			$Buff .= $Byte;
			$CharNum += 1;
			$LineLength = 27 + ($CharNum*4/3) + (($KI+$KO)*4) + 2;
			if($CharType eq 'K') {$LineLength += 4;}
			if($CharEndFlag && $LineLength>=70) {
				&jcode::convert(\$Buff, "jis");
				push(@SplitedWordList, $Buff);
				$Buff = '';
				$CharNum = 0;
				$CharType = 0;
				$KI = 0;
				$KO = 0;
			}
			$i ++;
		}
		&jcode::convert(\$Buff, "jis");
		push(@SplitedWordList, $Buff);

		for $SplitedWord (@SplitedWordList) {
			$EncodedString .= '=?ISO-2022-JP?B?';
			$BitStream = unpack("B*", $SplitedWord);
			$i = 0;
			while($chunk = substr($BitStream, $i*6, 6)) {
				unless(length($chunk) == 6) {
					$chunk = pack("B6", $chunk);
					$chunk = unpack("B6", $chunk);
				}
				$ByteChunk = sprintf("%08d", $chunk);
				$PackedByteChunk = pack("B8", $ByteChunk);
				$DecimalNum = unpack("C", $PackedByteChunk);
				$EncodedString .= substr($Base64Table, $DecimalNum, 1);
				$i++;
			}
			if(length($SplitedWord) % 3 == 1) {
				$EncodedString .= '==';
			} elsif(length($SplitedWord) % 3 == 2) {
				$EncodedString .= '=';
			}
			$EncodedString .= '?='."\n ";
		}
		$EncodedString =~ s/\n $//;
	} else {
		$EncodedString = $String;
	}
	return $EncodedString;
}
1;

