#!/usr/local/bin/perl

###新規登録専用CGI

# 作業用ディレクトリ
$PCMOJPATH='/home/homepage/public_html/r';

##新型スーパードメイン
#テスト環境ＣＧＩルート
#$PCSSL_10 = 'http://anetm.com/test/r';	#ＳＳＬ
#$PCSSL_20 = 'http://anetm.com/test/r';	#通常


#本番環境ＣＧＩルート
$PCSSL_10 = 'http://anetm.com/r';	#ＳＳＬ
$PCSSL_20 = 'http://anetm.com/r';	#通常



require "$PCMOJPATH/SUB/SUB.CGI";

#メール設定
#$sendmail = '/usr/lib/sendmail';
$sendmail = '/usr/sbin/sendmail';
#日本語
#日本語
require "jcode.pl";
require 'UTIL.PL';
use MIME::Lite;
use MIME::Base64;

require "$PCMOJPATH/head01.cgi";
CAL_HEAD01();

# メール取得時の最大件数
$read_message_max_count = 20;

# 取得したメールの内容を記録 (0:しない  1:する)
$message_files_backup = 0;

# セッションの有効期限 (単位: 分)
$session_dir_valid_time = 60;

# ログファイルの有効期限 (単位: 分)
$session_log_valid_time = 60;

# ファイル名を指定しない時に表示されるファイル
$default_index_file = 'index.htm';


$GET_POP3_DOMAIN = 'anetm.com';
$GET_POP3_USER = 'rri@anetm.com';
$GET_POP3_PASS = 'rripass';




require "$PCMOJPATH/DSP/CHK_EMREGOK.CGI";
require "$PCMOJPATH/DSP/CHK_MOBEMAIL.CGI";


	#-----
	$ENV{'TZ'} = 'JST-9';
	umask 0;

	use Socket;
	require "$PCMOJPATH/base64.pl";

	&decode;


	##$Ipnam = $ENV{"REMOTE_ADDR"};

	$FlashSeq=10000;

	$pop3_request::log = '';

	($host, $port) = &split_hostname ($GET_POP3_DOMAIN);

	$msg = &connect_pop3 ($host, $port, $GET_POP3_USER, $GET_POP3_PASS);
	if ($msg) { &error_log ($msg, '..', ''); }

	#-----
	foreach (&mailbox_list) {


		$FlashSeq++;

		$Htmldata='';

		($mail_number) = split;
		$mail_body = &read_message ($mail_number);


		$MailFromS="";
		$MailBodyS="";

		&tempfile_extract (split (/\n/, $mail_body));

		##左側からスペース、または文字列最後までを抜き取る
		$MailFromS11=$MailFromS;
		$MailFromSLen=sub_p16strlength($MailFromS);
		$MailFromSLenC=0;
		$MailFromSLenS="";
		$MailFromSLenNOW="";
		while(1){
			$MailFromSLenC++;
			if ($MailFromSLenC>$MailFromSLen){
				last;
			}
			$MailFromSLenS=substr($MailFromS,$MailFromSLenC-1,1);
			if ($MailFromSLenS eq ' '){
				last;
			}
			$MailFromSLenNOW .= $MailFromSLenS;
		}

		$MailFromS=$MailFromSLenNOW;
		$Email=$MailFromS;

##print $MailBodyS;

$lenbody=sub_p16strlength($MailBodyS);

##スパムメールの可能性があるので、原則空メールのみ受付ます
if ($lenbody < 80){



		$age='';
		$MailBodyS=~ s/\n//ig;
		$MailBodyS=~ s/\s//ig;
		if (sub_p16strlength($MailBodyS) >= 10){
			$age=substr($MailBodyS,length($MailBodyS)-10,10);
		}
		if ( sub_p16strlength($age) eq 10 ) {
##			if ($age =~ /^[0-9]+$/){
			if ($age =~ /[^0-9]/){
			#}else{
				##print "$age\n";
				#半角英数字でないとき  ##20140310 追加 (iPhoneから送信 の文字列が10文字でばぐってた)
				$age='';
			}
		}else{
			#半角英数字でないとき
			if (sub_p16strlength($age) eq 0){
			}else{
				$age='';
			}
		}


print "*".$Email."*".$lenbody."\r\n";

		##携帯からのメールアドレスのみ受け付けるようにします。
		CHK_MOBEMAIL(); 

		if ($chkstr eq 1){
print "CHK_EMREGOK()\n";
			#七福神
			$AniID=2000;
			$Hsnymd=$Trkymd;
			SQL_UPD_5020_ANIIDEMAILHSNYMD();

			CHK_EMREGOK();
		}
##スパムメールの可能性があるので、原則空メールのみ受付ます
}else{
print "spam->*".$Email."*".$lenbody."\r\n";
}


		last if (--$read_message_max_count < 1);

	}
	&quit_pop3;


print "正常に終了しました\n";

exit;
######################################################以降
#-----
# 専用サブルーチン
#-----
# セッション終了時の中継用
sub go_to_tempfiles_directory {
	my $location = shift;
	print "Pragma: no-cache\n";
	print "Cache-control: no-cache\n";
	print "Location: $location\n";
	print "Content-type: text/html\n\n";
	print "<HTML>\n<HEAD>\n<TITLE>session $mailex_session_number</TITLE>\n";
	print qq{<META HTTP-EQUIV="refresh" CONTENT="5;url=$location">\n};
	print "</HEAD>\n\n<BODY>";
	print qq{ジャンプしない場合は<A HREF="$location">こちら</A>をクリックしてください。};
	print "</BODY>\n</HTML>\n";
}

#-----
# メッセージから添付ファイルを抽出
sub tempfile_extract {
	my (@mail_text) = @_;
	my ($boundary, $text, $back, $flag, $encode, $filedata, $filename, $tempfile, $binarydata, $i) = ();

	$boundary = $back = '';
	$flag = 0;



$MailFromS="";
$MailBodyS="";

	$BodyFlg=0;
	$maillen=0;

	while (defined ($text = shift (@mail_text))) {
		if (($boundary eq '') and ($back.$text =~ m{Content-Type:\s+multipart/mixed}i) and ($text =~ /boundary="(.+)"/i)) {
			$boundary = $1;
		}
		if (($boundary ne '') and ($text =~ /--$boundary/)) {
			$flag = 1;
			last;
		}

		##送信者を取り出します
		if (($text =~ m/From:\s+/i) and ($text =~ /\<(.+)\>/i) ){
			$MailFromS = $1;
		}

##ヘッダ内で、From:を発見した場合は、以降の改行まですべて取り出します。
		if (($text =~ m/From:\s+/i) and ($text =~ /\s(.+)/i) and sub_p16strlength($MailFromS) eq 0){
			$MailFromS = $1;
                }




		$back = $text;

                if ($BodyFlg eq 0 ){
			
			$maillen=sub_p16strlength($back);
			#２以下の文字数が、２回以上連続したら、本文だ！
			if ($maillen <= 2){
				$maillen2++;			

				if ($maillen2 eq 1){
					$BodyFlg=1;
				}
			}else{
				$maillen2=0;
			}

		}

		if ($BodyFlg eq 1){
			##print "$text\n";
			$MailBodyS .= "$text";

		}

	}
$lws = '(?:(?:\x0D\x0A|\x0D|\x0A)?[ \t])+';
$ew_regex = '=\?ISO-2022-JP\?B\?([A-Za-z0-9+/]+=*)\?=';
$MailSubject =~ s/($ew_regex)$lws(?=$ew_regex)/$1/gio;
$MailSubject =~ s/$lws/ /go;
$MailSubject =~ s/$ew_regex/decode_base64($1)/egio;
jcode::convert(\$MailSubject, 'euc', 'jis');


	##return if (not $flag);

}

#-----
# エラー (ログあり)
sub error_log {
	my ($msg, $path, $msg2) = @_;
	&write_log ($msg, $path);
	&error ($msg, $msg2, qq{--- <A HREF="$mailex_logfile">Preview</A><BR><BR>\n});
	exit;
}

#-----
# ログ書き出し
sub write_log {
	my ($msg, $path) = @_;

	if ($path) {
#		my $host_addr = $ENV{'REMOTE_HOST'};
#		my $host_name = gethostbyaddr (pack ("C4", split (/\./, $host_addr)), 2);
#		if ($host_name eq '') { $host_name = $host_addr; } else { $host_name .= ' ('.$host_addr.')'; }

		open (LOG, "> $path/$mailex_log_filename");
		print LOG "HTTP_REFERER = $ENV{'HTTP_REFERER'}\n";
		print LOG "HTTP_USER_AGENT = $ENV{'HTTP_USER_AGENT'}\n\n";
		print LOG "$pop3_request::log";
		print LOG "$msg\n\n";
		close (LOG);
	}
}

#-----
# 汎用サブルーチン
#-----
# フォームデコード (簡易版)
sub decode {
	my ($buffer, @pairs, $pair, $name, $value) = ();

	if ($ENV{'REQUEST_METHOD'} eq 'POST') {
		read (STDIN, $buffer, $ENV{'CONTENT_LENGTH'});
	} else {
		$buffer = $ENV{'QUERY_STRING'};
	}

	@pairs = split (/&/, $buffer);

	foreach $pair (@pairs) {
		($name, $value) = split (/=/, $pair);
		$value =~ tr/+/ /;
		$value =~ s/%([0-9A-Fa-f][0-9A-Fa-f])/pack ("C", hex ($1))/eg;
		$FORM{$name} = $value;
	}
}

#-----
# エラー
sub error {
	my ($msg, $msg2, $msg3) = @_;
	print "Pragma: no-cache\n";
	print "Cache-control: no-cache\n";
	print "Content-type: text/html\n\n";
	print "<HTML>\n<HEAD>\n<TITLE>エラー出力</TITLE>\n</HEAD>\n\n";
	print "<BODY>\n<BIG><B>$msg</B></BIG>\n<PRE>$msg2</PRE>\n";
	print ("$msg3\n") if $msg3;
	print qq{<A HREF="javascript:history.back()">前のページに戻る</A><BR>\n};
	print "</BODY>\n</HTML>\n";
	exit;
}

#-----
# 指定ディレクトリ以下のファイルを削除
sub delete_files {
	my (@DIR, $path, $file) = ();
	$path = shift;

	chdir ($path) or return;

	opendir (DIR, '.');
	@DIR = readdir (DIR);
	closedir (DIR);

	foreach $file (sort @DIR) {
		if ((-d "$file") and ($file ne '.') and ($file ne '..')) {
			&delete_files ("$file");
			rmdir ($file);

		} elsif (-f "$file") {
			unlink ($file);
		}
	}
	chdir ('..');
}

#-----
# ホスト名とポート番号に分離
sub split_hostname {
	my $hostname = shift;
	my ($host, $port) = ();

	if ($hostname =~ /^([-.\w]+):([\d]+)$/) {
		$host = $1;
		$port = $2;
	} else {
		$hostname =~ /^([-.\w]+)/;
		$host = $1;
		$port = (getservbyname ('pop3','tcp') or 110);
	}
	return ($host, $port);
}

#-----
# POP3サーバーに接続
sub connect_pop3 {
	my ($connect_host, $port, $username, $password) = @_;

	my $iaddr = inet_aton ($connect_host) or return ("$connect_hostが見つかりません");
	my $sock_addr = pack_sockaddr_in ($port, $iaddr);

#	my $iaddr = (gethostbyname ($connect_host))[4] or return ("$connect_hostが見つかりません");
#	my $sock_addr = pack ("S n a4 x8", 2, $port, $iaddr);

	socket (POP3, PF_INET, SOCK_STREAM, 0) or return ('ソケットを生成出来ません。');
	connect (POP3, $sock_addr) or return ("$connect_host:$portに接続出来ません。");
	&connect_pop3_sub00 ("CONNECT $connect_host:$port");

	select (POP3); $| = 1; select (STDOUT);
	&connect_pop3_sub01;

	# 認証
	print POP3 &connect_pop3_sub00 ("USER $username");
	if (not &connect_pop3_sub01) {
		$pop3_request::log .= "\n";
		return ("ログイン出来ませんでした。");
	}

	print POP3 &connect_pop3_sub00 ("PASS $password");
	if (not &connect_pop3_sub01) {
		$pop3_request::log .= "\n";
		return ("ログイン出来ませんでした。");
	}

	return ('');
}

sub connect_pop3_sub00 {
	my $arg0 = shift;
	if ($arg0 =~ /^(PASS)\s+(\S+)$/i) {
		my ($cmd, $arg1) = ($1, $2);
		$arg1 =~ s/./*/g;
		$pop3_request::log .= ">$cmd $arg1\n";
	} else {
		$pop3_request::log .= ">$arg0\n";
	}
	return ("$arg0\r\n");
}

sub connect_pop3_sub01 {
	my $res = <POP3>;
	$res =~ s/[\r\n]//g;
	$pop3_request::log .= "$res\n";
	return ($res, $res =~ /^\+OK\s+/i);
}

#-----
# POP3サーバーから切断
sub quit_pop3 {
	print POP3 &connect_pop3_sub00 ('QUIT');
	&connect_pop3_sub01;
	$pop3_request::log .= "\n";
}

#-----
# メールの一覧を取得
sub mailbox_list {
	my ($res, @list) = ();
	print POP3 &connect_pop3_sub00 ('LIST');
	while ($res = <POP3>){
		$res =~ s/[\r\n]//g;
		last if ($res eq '.');
		$pop3_request::log .= "$res\n";
		push (@list, $res) if ($res =~ /^\d+\s+\d+$/);
	}
	return (@list);
}

#-----
# メールを受信
sub read_message {
	my $mail_number = shift;
	if ($mail_number =~ /^(\d+)/) { $mail_number = $1; } else { return (''); }

	print POP3 &connect_pop3_sub00 ("RETR $mail_number");
	&connect_pop3_sub01 or return ('');

	my ($res, $message) = ();
	while ($res = <POP3>){
		$res =~ s/[\r\n]//g;
		last if ($res eq '.');
		$message .= "$res\n";
	}
	print POP3 &connect_pop3_sub00 ("DELE $mail_number");
	return ($message);
}



#-----
# メールを削除
sub dele_message {

	print POP3 &connect_pop3_sub00 ("DELE $mail_number");

}


sub sub_p16strlength {

	# サブルーチンで引数を受け取る
	my ($arg1) = @_;

	$arg1 = $arg1.'';

	return length($arg1);

}
1;


