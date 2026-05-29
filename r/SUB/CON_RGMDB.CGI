#!/usr/local/bin/perl
##########################################
#  ＤＢ接続  1999.10.16
#
#	引数 IN   なし
#	引数 OUT  なし
#	
#	備考
#  			AiNetMakotoMakotoSystems
#  			Makoto.Tsurumaru
##########################################
sub CON_RGMDB {



#本番環境

#	$strDatabase = 'rdb';                #データーベース名
#	$strUser = 'homepage';                        #ユーザー名
#	$strPassword = '0120';                    #パスワード


##テスト環境

#	$strDatabase = 'testrdb';                #データーベース名
#	$strUser = 'homepage';                        #ユーザー名
#	$strPassword = '0120';                    #パスワード

#	$objDbh = DBI->connect("DBI:mysql:$strDatabase", $strUser, $strPassword);

#DB専用本番環境

#	$strDatabase = 'rdb';                #データーベース名
#	$strUser = 'homepage';                        #ユーザー名
#	$strPassword = '0120';                    #パスワード
#	$hostname = '192.168.1.2';

#	$objDbh = DBI->connect("DBI:mysql:$strDatabase:$hostname", $strUser, $strPassword);

#DB専用テスト環境

#	$strDatabase = 'testrdb';                #データーベース名
#	$strUser = 'homepage';                        #ユーザー名
#	$strPassword = '0120';                    #パスワード
#	$hostname = '192.168.1.2';

#	$objDbh = DBI->connect("DBI:mysql:$strDatabase:$hostname", $strUser, $strPassword);


#	$strDatabase = 'rqm';                #データーベース名
#	$strUser = 'requestem';                        #ユーザー名
#	$strPassword = 'makorin';                    #パスワード
#	$hostname = '';

	$strDatabase = 'rdb';                #データーベース名
	$strUser = 'homepage';                        #ユーザー名
	$strPassword = 'mako';                    #パスワード
	$hostname = '';

#	$strDatabase = 'testrdb';                #データーベース名
#	$strUser = 'homepage';                        #ユーザー名
#	$strPassword = 'mako';                    #パスワード
#	$hostname = '';

	$objDbh = DBI->connect("DBI:mysql:$strDatabase", $strUser, $strPassword);

	$query = "set names sjis;";
	$objDbh->do($query);

}

1;
