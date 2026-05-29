#! /bin/sh

#****************************************************************
# 【シェル名】：checktool.sh
# 【作成日】  ：2011/12/14
# 【更新日】  ：2018/03/12
# 【Version】 ：2.0.3
# 【概要】    ：シェルが動作している環境とモジュール動作保証環境
#               をチェック、または環境の情報を表示する。
#****************************************************************

#****************************************************************
# 【関数】：バージョン情報表示
# 【引数】：なし
# 【概要】：ツールのバージョン情報を表示する
#****************************************************************
printVer() {
	printEcho "-------------------------------------------------------"
	printEcho "checktool version 2.0.3"
	printEcho "チェック日付：`date`"
	printEcho "-------------------------------------------------------"
}

#****************************************************************
# 【関数】：使用方法表示
# 【引数】：なし
# 【概要】：使用方法を標準出力する
#****************************************************************
printUsage() {
	echo "Java版チェックツール使用方法 : ./checktool -java [-o NewFileName]"
	echo "PHP 版チェックツール使用方法 : ./checktool -php [-o NewFileName]"
}

#****************************************************************
# 【関数】：キー情報取得処理
# 【引数】：第一パラメータ（キーワード）第二パラメータ（ファイル名）
# 【概要】：ファイルに記載されたKey=valからvalを取得する
#****************************************************************
parseFile() {
	echo `grep "$1" "$2" | sed -e 's/ //g' -e 's/"//g' -e 's/\r//g' | cut -d"=" -f2`
}

#****************************************************************
# 【関数】：出力先切換え(タイトル表示用)
# 【引数】：第一パラメータ（出力キーワード）
# 【概要】：-oありの場合はファイルに出力（なしの場合は標準出力）
#****************************************************************
printTitle(){
	if [ $PARAM_CNT = 1 ]; then
		echo ""
		echo $1
	else
		echo "" >> $OUT_FILE
		echo $1 >> $OUT_FILE
	fi
}

#****************************************************************
# 【関数】：出力先切換え(echo コマンド用)
# 【引数】：第一パラメータ（出力キーワード）
# 【概要】：-oありの場合はファイルに出力（なしの場合は標準出力）
#****************************************************************
printEcho(){
	if [ $PARAM_CNT = 1 ]; then
		echo $1
	else
		echo $1 >> $OUT_FILE
	fi
}

#****************************************************************
# 【関数】：出力先切換え(cat コマンド用)
# 【引数】：第一パラメータ（出力キーワード）
# 【概要】：-oありの場合はファイルに出力（なしの場合は標準出力）
#****************************************************************
printCat(){
	if [ $PARAM_CNT = 1 ]; then
		$1
	else
		$1 >> $OUT_FILE
	fi
}

#****************************************************************
# 【関数】：出力先切換え(java コマンド用)
# 【引数】：第一パラメータ（出力キーワード）
# 【概要】：-oありの場合はファイルに出力（なしの場合は標準出力）
#****************************************************************
printJava(){
	if [ $PARAM_CNT = 1 ]; then
		java -version
	else
		java -version 2>>$OUT_FILE
	fi
}

#================================================================
# 引数チェック
# ($#:引数の数、$1:第一パラメータ)
#================================================================
if ! ( [ $# = 1 ] || [ $# = 3 ] ); then
	printUsage
	exit 1
fi

if ! ( [ $1 = "-java" ] || [ $1 = "-php" ] ); then
	printUsage
	exit 1
fi

if [ $# = 3 ]; then
	if [ ! $2 = "-o" ]; then
		printUsage
		exit 1
	fi

	if [ -f "$3" ]; then
		echo "$3は既にファイルが存在する為、処理を中止します。"
		echo "ファイルへ出力する場合は新規ファイルを指定して下さい。"
		exit 1
	fi
	
	(echo -n >> $3) 1>/dev/null 2>/dev/null
	if [ $? != 0 ]; then
		echo "$3は存在しないパスの為、処理を中止します。"
		exit 1
	fi
	
	OUT_FILE=$3
fi
PARAM_CNT=$#

#================================================================
# 0．チェックツールのVer情報を表示する
#================================================================
printVer

#================================================================
# 1．OSのディストリビューション
#================================================================
REDHAT_FLG=0
printTitle "■1．OSのディストリビューション"
if [ -f /etc/redhat-release ]; then
	REDHAT_INFO="/etc/redhat-release"
	printEcho "Check OK."
else
	echo ""
	echo "OSのバージョン情報ファイルをフルパスで入力して下さい。"
	echo "(例) /etc/redhat-release"
	read REDHAT_INFO
	if [ -z $REDHAT_INFO ]; then
		printEcho "OSのバージョン情報ファイルが未入力です。"
		REDHAT_FLG=1
	elif [ -d $REDHAT_INFO ]; then
		printEcho "$REDHAT_INFO はディレクトリが指定されています。"
		REDHAT_FLG=1
	elif [ ! -f $REDHAT_INFO ]; then
		printEcho "$REDHAT_INFO ファイルが存在しません。"
		REDHAT_FLG=1
	else
		printEcho "Check OK."
	fi
fi

#================================================================
# 2．ツール使用コマンド
#================================================================
printTitle "■2．ツール使用コマンド"
which cat 1>/dev/null 2>/dev/null
if [ $? != 0 ]; then
	printEcho "cat コマンドが見つからない為、処理を中止します。"
	exit 1
fi
printEcho "cat => OK"

which grep 1>/dev/null 2>/dev/null
if [ $? != 0 ]; then
	printEcho "grep コマンドが見つからない為、処理を中止します。"
	exit 1
fi
printEcho "grep => OK"

which sed 1>/dev/null 2>/dev/null
if [ $? != 0 ]; then
	printEcho "sed コマンドが見つからない為、処理を中止します。"
	exit 1
fi
printEcho "sed => OK"

which cut 1>/dev/null 2>/dev/null
if [ $? != 0 ]; then
	printEcho "cut コマンドが見つからない為、処理を中止します。"
	exit 1
fi
printEcho "cut => OK"

nslookup_FLG=0
which nslookup 1>/dev/null 2>/dev/null
if [ $? != 0 ]; then
	printEcho "nslookup コマンドが見つかりません。"
	nslookup_FLG=1
else
	printEcho "nslookup => OK"
fi

which_java_FLG=0
if [ $1 = "-java" ]; then
	which java 1>/dev/null 2>/dev/null
	if [ $? != 0 ]; then
		printEcho "java コマンドが見つかりません。"
		which_java_FLG=1
	else
		printEcho "java => OK"
	fi
fi

which_php_FLG=0
if [ $1 = "-php" ]; then
	which php 1>/dev/null 2>/dev/null
	if [ $? != 0 ]; then
		printEcho "php コマンドが見つかりません。"
		which_php_FLG=1
	else
		printEcho "php => OK"
	fi
fi

openssl_FLG=0
which openssl 1>/dev/null 2>/dev/null
if [ $? != 0 ]; then
	printEcho "openssl コマンドが見つかりません。"
	openssl_FLG=1
else
	printEcho "openssl => OK"
fi

httpd_FLG=0
if [ ! -f /usr/sbin/httpd ]; then
	echo ""
	echo "httpdコマンドが見つかりません。"
	echo "httpdコマンドをフルパスで入力して下さい。"
	echo "(例) /usr/sbin/httpd"
	echo "パスが分からない場合は何も入力せずエンターを押して下さい。"
	read HTTPD_INFO
	if [ -z $HTTPD_INFO ]; then
		printEcho "httpdコマンドのパスが未入力です。"
		httpd_FLG=1
	elif [ -d $HTTPD_INFO ]; then
		printEcho "$HTTPD_INFO はディレクトリが指定されています。"
		httpd_FLG=1
	elif [ ! -f $HTTPD_INFO ]; then
		printEcho "$HTTPD_INFO ファイルが存在しません。"
		httpd_FLG=1
	else
		printEcho "$HTTPD_INFO => OK"
	fi
else
	printEcho "/usr/sbin/httpd => OK"
	HTTPD_INFO="/usr/sbin/httpd"
fi

CATALINA_HOME_FLG=0
JAVA_HOME_FLG=0
if [ $1 = "-java" ]; then
	echo ""
	echo "tomcatのインストールディレクトリをフルパスで入力して下さい。"
	echo "パスが分からない場合は何も入力せずエンターを押して下さい。"
	read CATALINA_HOME
	if [ ! -f $CATALINA_HOME/bin/version.sh ]; then
		printEcho "CATALINA_HOME/bin/version.sh ファイルが存在しません。"
		printEcho "CATALINA_HOME =【Tomcatインストールディレクトリ】が環境変数に設定されていない可能性があります。"
		CATALINA_HOME_FLG=1
	else
		printEcho "$CATALINA_HOME/bin/version.sh => OK"
	fi
fi

#================================================================
# 3．OSのディストリビューションバージョン
#================================================================
printTitle "■3．OSのバージョン情報"
if [ $REDHAT_FLG = 0 ]; then
	printCat "cat $REDHAT_INFO"
else
	printEcho "OSのバージョン情報ファイルが見つからない為、表示できません。"
fi

#================================================================
# 4．Webサーバのバージョン
#================================================================
printTitle "■4．Webサーバのバージョン情報"
if [ $httpd_FLG = 0 ]; then
	printCat "$HTTPD_INFO -v"
else
	printEcho "httpdコマンドが見つからない為、表示できません。"
fi

#================================================================
# 5．IdPの名前解決
#================================================================
printTitle "■5．IdPとの通信の事前確認"
if [ $nslookup_FLG = 0 ]; then
	CMD_0501=`nslookup id.smt.docomo.ne.jp | grep Name | grep id.smt.docomo.ne.jp`
	if [ -z "$CMD_0501" ]; then
		printEcho "IdP(id.smt.docomo.ne.jp)の名前解決に失敗しました。"
	else
		printEcho "IdP(id.smt.docomo.ne.jp)の名前解決 => OK"
	fi
	CMD_0502=`nslookup conf.uw.docomo.ne.jp | grep Name | grep conf.uw.docomo.ne.jp`
	if [ -z "$CMD_0502" ]; then
		printEcho "IdP(conf.uw.docomo.ne.jp)の名前解決に失敗しました。"
	else
		printEcho "IdP(conf.uw.docomo.ne.jp)の名前解決 => OK"
	fi
else
	printEcho "nslookup コマンドが見つからない為、確認をスキップしました。"
fi

#================================================================
# 6．Javaバージョン
#================================================================
printTitle "■6．Javaバージョン"
if [ $1 = "-java" ]; then
	if [ $which_java_FLG = 0 ]; then
		printJava
	else
		printEcho "java コマンドが見つからない為、表示できません。"
	fi
else
	printEcho "起動パラメータが -php の為、確認をスキップしました。"
fi

#================================================================
# 7．Tomcatバージョン
#================================================================
printTitle "■7．Tomcatバージョン"
if [ $1 = "-java" ]; then
	if [ $CATALINA_HOME_FLG = 0 ]; then
		printCat "$CATALINA_HOME/bin/version.sh"
	else
		printEcho "CATALINA_HOME/bin/version.sh ファイルが見つからない為、表示できません。"
	fi
else
	printEcho "起動パラメータが -php の為、確認をスキップしました。"
fi

#================================================================
# 8．PHPの各種情報
#================================================================
printTitle "■8．PHPの各種情報"
if [ $1 = "-php" ]; then
	if [ $which_php_FLG = 0 ]; then
		CMD_0801=`php -i | grep "PHP Version" | grep "5.6"`
                CMD_0805=`php -i | grep "PHP Version" | grep "7.1"`
		CMD_0802=`php -i | grep -i "mcrypt support" | grep "enabled"`
		CMD_0803=`php -i | grep "OpenSSL support" | grep "enabled"`
		CMD_0804=`php -i | grep -i "CURL support" | grep "enabled"`
		
		if [ -z "$CMD_0801" -a  -z "$CMD_0805" ]; then
			printEcho "PHP Version => NG (5.6.x または 7.1.xではありません)"
		else 
			printEcho "PHP Version => OK"
		fi
		
		if [ -z "$CMD_0803" ]; then
			printEcho "OpenSSL supportの拡張モジュールが使用不可になっています。"
		else
			printEcho "OpenSSL support => OK"
		fi

		if [ -z "$CMD_0804" ]; then
			printEcho "CURL supportの拡張モジュールが使用不可になっています。"
		else
			printEcho "CURL support => OK"
		fi
	else
		printEcho "php コマンドが見つからない為、表示できません。"
	fi

else
	printEcho "起動パラメータが -java の為、確認をスキップしました。"
fi

#================================================================
# 9～15．Javaライブラリ設定ファイル（rplib.conf）の 確認
#================================================================
echo ""
printTitle "■9～15．Javaライブラリ設定ファイル（rplib.conf）確認"

if [ $1 = "-java" ]; then
    JAVAINFO_FILE_PATH="/rp/conf/rplib.conf"

    CMD_0901_FLG=0
    CMD_1001_FLG=0
    CMD_1101_FLG=0
    CMD_1102_FLG=0
    CMD_1103_FLG=0
    CMD_1104_FLG=0
    CMD_1105_FLG=0

    if [ ! -r "$JAVAINFO_FILE_PATH" ]; then
	    printEcho "$JAVAINFO_FILE_PATH ファイルが存在しません。又はアクセス権が不正です。"
    else
	    printTitle "■9．設定ファイル（rplib.conf）redirect_uri の確認"
	    CMD_0901=`parseFile "redirect_uri" $JAVAINFO_FILE_PATH`
	    if [ -z "$CMD_0901" ]; then
		    printEcho "rplib.conf ファイルの redirect_uri が定義されていません。"
		    CMD_0901_FLG=1
	    else
		    printEcho "redirect_uri 未入力チェック => OK"
	    fi

	    printTitle "■10．設定ファイル（rplib.conf）auth_uri の確認"
	    CMD_1001=`parseFile "auth_uri" $JAVAINFO_FILE_PATH`
	    if [ -z "$CMD_1001" ]; then
		    printEcho "rplib.conf ファイルの auth_uri が定義されていません。"
		    CMD_1001_FLG=1
	    else
		    printEcho "auth_uri 未入力チェック => OK"
	    fi

	    printTitle "■11．設定ファイル（rplib.conf）token_uri の確認"
	    CMD_1101=`parseFile "token_uri" $JAVAINFO_FILE_PATH`
	    if [ -z "$CMD_1101" ]; then
		    printEcho "rplib.conf ファイルの token_uri が定義されていません。"
	    else
		    printEcho "token_uri 未入力チェック => OK"
	    fi

	    printTitle "■12．設定ファイル（rplib.conf）info_uri の確認"
	    CMD_1102=`parseFile "info_uri" $JAVAINFO_FILE_PATH`
	    if [ -z "$CMD_1102" ]; then
		    printEcho "rplib.conf ファイルの info_uri が定義されていません。"
	    else
		    printEcho "info_uri 未入力チェック => OK"
	    fi

	    printTitle "■13．設定ファイル（rplib.conf）client_id の確認"
	    CMD_1103=`parseFile "client_id" $JAVAINFO_FILE_PATH`
	    if [ -z "$CMD_1103" ]; then
		    printEcho "rplib.conf ファイルの client_id が定義されていません。"
	    else
		    printEcho "client_id 未入力チェック => OK"
	    fi

	    printTitle "■14．設定ファイル（rplib.conf）client_secret の確認"
	    CMD_1104=`parseFile "client_secret" $JAVAINFO_FILE_PATH`
	    if [ -z "$CMD_1104" ]; then
		    printEcho "rplib.conf ファイルの client_secret が定義されていません。"
	    else
		    printEcho "client_secret 未入力チェック => OK"
	    fi

	    printTitle "■15．設定ファイル（rplib.conf）scopes の確認"
	    CMD_1105=`parseFile "scopes" $JAVAINFO_FILE_PATH`
	    if [ -z "$CMD_1105" ]; then
		    printEcho "rplib.conf ファイルの scopes が定義されていません。"
	    else
		    printEcho "scopes 未入力チェック => OK"
	    fi
    fi
else
	printEcho "起動パラメータが -php の為、確認をスキップしました。"
fi

#================================================================
# 16～22．PHPライブラリ設定ファイル（rplib.conf）の確認
#================================================================
printTitle "■16～22．PHPライブラリ設定ファイル（rplib.conf）確認"
CMD_1801_FLG=0
if [ $1 = "-php" ]; then
        PHPINFO_FILE_PATH="/rp/conf/rplib.conf"

	if [ ! -r "$PHPINFO_FILE_PATH" ]; then
		printEcho "$PHPINFO_FILE_PATH ファイルが存在しません。又はアクセス権が不正です。"
		CMD_1801_FLG=1
	else
		printTitle "■16．設定ファイル（rplib.conf）redirect_uriの確認"
		CMD_1601=`parseFile "redirect_uri" $PHPINFO_FILE_PATH`
		if [ -z "$CMD_1601" ]; then
			printEcho "rplib.conf ファイルの redirect_uri が定義されていません。"
		else
			printEcho "redirect_uri 未入力チェック => OK"
		fi
		
		printTitle "■17．設定ファイル（rplib.conf）auth_uri の確認"
		CMD_1701=`parseFile "auth_uri" $PHPINFO_FILE_PATH`
		if [ -z "$CMD_1701" ]; then
			printEcho "rplib.conf ファイルの auth_uri が定義されていません。"
		else
			printEcho "auth_uri 未入力チェック => OK"
		fi

		printTitle "■18．設定ファイル（rplib.conf）token_uri の確認"
		CMD_1801=`parseFile "token_uri" $PHPINFO_FILE_PATH`
		if [ -z "$CMD_1801" ]; then
			printEcho "rplib.conf ファイルの token_uri が定義されていません。"
			CMD_1801_FLG=1
		else
			printEcho "token_uri 未入力チェック => OK"
		fi

		printTitle "■19．設定ファイル（rplib.conf）info_uri の確認"
		CMD_1802=`parseFile "info_uri" $PHPINFO_FILE_PATH`
		if [ -z "$CMD_1802" ]; then
			printEcho "rplib.conf ファイルの info_uri が定義されていません。"
			CMD_1801_FLG=1
		else
			printEcho "info_uri 未入力チェック => OK"
		fi

		printTitle "■20．設定ファイル（rplib.conf）client_id の確認"
		CMD_1803=`parseFile "client_id" $PHPINFO_FILE_PATH`
		if [ -z "$CMD_1803" ]; then
			printEcho "rplib.conf ファイルの client_id が定義されていません。"
			CMD_1801_FLG=1
		else
			printEcho "client_id 未入力チェック => OK"
		fi

		printTitle "■21．設定ファイル（rplib.conf）client_secret の確認"
		CMD_1804=`parseFile "client_secret" $PHPINFO_FILE_PATH`
		if [ -z "$CMD_1804" ]; then
			printEcho "rplib.conf ファイルの client_secret が定義されていません。"
			CMD_1801_FLG=1
		else
			printEcho "client_secret 未入力チェック => OK"
		fi

		printTitle "■22．設定ファイル（rplib.conf）scopes の確認"
		CMD_1805=`parseFile "scopes" $PHPINFO_FILE_PATH`
		if [ -z "$CMD_1805" ]; then
			printEcho "rplib.conf ファイルの scopes が定義されていません。"
			CMD_1801_FLG=1
		else
			printEcho "scopes 未入力チェック => OK"
		fi
	fi
else
	printEcho "起動パラメータが -java の為、確認をスキップしました。"
fi

printEcho ""

exit 0
