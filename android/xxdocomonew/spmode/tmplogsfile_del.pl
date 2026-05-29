#!/usr/local/bin/perl
## ht system
## htlogs_del.pl
## ログファイル整理プログラム
## 	ログファイルの削除対象として「最終更新日からの経過日数」を第１引数で指定してください。(半角数字 1以上)
##      例えば、７日以前のファイルを削除する場合は、を第１引数に「 7 」を指定してください。
##	Create Ainetmakoto. 2009.09.10

##use strict;
##use warnings;

## 設定 ################################

##my $log_write_deldays=$ARGV[0];	#削除する日数

$log_write_deldays = '60';  ##約２ヶ月間保持します。

$log_write_deltimes = '5';  ##約5分間保持します。

$log_write_delapktimes = '60';  ##約60分間保持します。

## 設定 ################################



## 設定はここまでです。
## 以降はメインルーチンとなります。

# 作業用ディレクトリ
use FindBin qw($Dir);
my $PCMOJPATH=$Dir;


my $logfilepath = "$PCMOJPATH/../log/*.log";

my $cmd;

##1マイナスします
$log_write_deldays--;

##$cmd = "find ".$PCMOJPATH."/log/"." -name \"*.log\" -mtime +".$log_write_deldays." -exec rm {} \\;";
$cmd = "find ".$PCMOJPATH."/tmp/"." -name \"*.log\" -mtime +".$log_write_deldays." -exec rm {} \\;";
print $cmd."\n";
system($cmd);
$cmd = "find ".$PCMOJPATH."/scptok/"." -name \"*\" -mmin +".$log_write_deltimes." -exec rm {} \\;";
print $cmd."\n";
system($cmd);
$cmd = "find ".$PCMOJPATH."/sspoppr/"." -name \"*\" -mmin +".$log_write_deltimes." -exec rm {} \\;";
print $cmd."\n";
system($cmd);
$cmd = "find ".$PCMOJPATH."/svo01/"." -name \"*.apk\" -mmin +".$log_write_delapktimes." -exec rm {} \\;";
print $cmd."\n";
system($cmd);

print "ログ削除しました。\n";

exit;

