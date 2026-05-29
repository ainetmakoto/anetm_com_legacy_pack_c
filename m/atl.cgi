#!/usr/local/bin/perl


	#時刻を取得する
	($sec,$min,$hour,$mday,$mon,$year,$wday,$yday,$isdst) = gmtime(time + 9*60*60);
	#($sec, $min, $hour, $mday, $mon, $year,$wday,$yday,$isdst) = localtime(time);

	$year += 1900;
	$year = substr($year+10000,1,4);
	$mon = substr($mon+100+1,1,2);
	$mday = substr($mday+100,1,2);
	$hour = substr($hour+100,1,2);
	$min = substr($min+100,1,2);
	$sec = substr($sec+100,1,2);
    	$Trkymd = $year.$mon.$mday;
    	$Trktim = $hour.':'.$min.':'.$sec;

	$y0="日"; $y1="月"; $y2="火"; $y3="水"; $y4="木"; $y5="金"; $y6="土";
	$week = ($y0,$y1,$y2,$y3,$y4,$y5,$y6) [$wday];
	$now = "$year/$mon/$mday($week)$hour:$min:$sec";


$cmdnam = "/home/homepage/atlinkrss";

eval {
	system($cmdnam);
};


##Perl の SQL ファイルを PHP 版へ変換します。
use FindBin qw($Dir);
$PCMOJPATH=$Dir;
use Encode;

$PC_Refurladr="http://www.at-link.ad.jp/bs/start?aid=00556";
##$PC_Refurladr="http://www.at-link.ad.jp/";



$getfilelistpath="/home/homepage/public_html/atlinkrss/html";
$putfilelistpath="$PCMOJPATH/";


##ファイルの一覧を取得します
my $dir = $getfilelistpath;	# 対象ディレクトリ名(相対パスでもOKです)

opendir DH, $dir or die "$dir:$!";
while (my $file = readdir DH) {
	next if $file =~ /^\.{1,2}$/;	# '.'や'..'も取れるので、スキップする
	
	$getkaku = substr($file,length($file)-3,3);

	if ($file eq 'index.htm' or $file eq 'index.html' ){
		print $file, " 変換しません\n";
	}else{
	##ファイルをオープンして変換作業を行います。
		$PistrREPLACE_FILE_MOTO=$getfilelistpath."/".$file;
		print $PistrREPLACE_FILE_MOTO."\n";
		GET_RSSDATA();
	}
}
	$Htmldata = $get_rssdatahtml;

	##データページ（データ分ループして作成します。）
	$Fnam= "atlindex.htm";
	open (OUTFILE,">$PCMOJPATH/$Fnam") or die "Can't make serverside file!\n";
	print OUTFILE $Htmldata;
	close(OUTFILE);
	# パーミッションを変更 
	chmod (0666, "$PCMOJPATH/$Fnam"); 

	$roopr=0;
	while(1){
		$roopr++;
		if ($roopr>3){
			last;
		}
		if ($roopr eq 1){
			$PCMOJPATH='/home/homepage/public_html/ATLINK';
			#$PCMOJPATH='/home/homepage/public_html/test/ATLINK';
		}
		if ($roopr eq 2){
			$PCMOJPATH='/home/homepage/public_html/atlink';
			#$PCMOJPATH='/home/homepage/public_html/test/atlink';
		}
		if ($roopr eq 3){
			$PCMOJPATH='/home/homepage/public_html/at-link';
			#$PCMOJPATH='/home/homepage/public_html/test/at-link';
		}

		GET_HTMLDATA();
	}









print "終了しました\n";

exit;


sub GET_HTMLDATA{


	$Htmldata = '';

	$Htmldata .= "<HTML>\n";
	$Htmldata .= "<HEAD>\n";
	$Htmldata .= "<TITLE>at+link専用サーバ・サービス:割引きサービス希望の方はこちらから</TITLE>\n";
	$Htmldata .= "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	$Htmldata .= "\n";
#	$Htmldata .= "<meta name=\"description\" content=\"専用レンタルサーバーをご利用なら、ここがお勧めです。無償ソ\フトインストールあり。\">\n";
#	$Htmldata .= "<meta name=\"keywords\" content=\"専用レンタルサーバー,レンタルサーバー,at-link,AT-LINK,サーバー,ドメイン取得,アイネットマコト,高速レンタルサーバー,サーバ,開発,インターネット,サポート,インストール,\">\n";

	$Htmldata .= "<meta name=\"description\" content=\"専用レンタルサーバーならお勧め。割引きの方法はアイネットマコトのページから。\">\n";
	$Htmldata .= "<meta name=\"keywords\" content=\"専用レンタルサーバー,レンタルサーバー,at-link,AT-LINK,at+link,at,link,割引,格安,お得,サーバー,ドメイン取得,アイネットマコト,高速レンタルサーバー,サーバ,開発,インターネット,サポート,インストール,\">\n";

	$Htmldata .= "<meta name=\"verify-v1\" content=\"1nHbfTyFDzUXsjZNUfevAWoYopKegqwVBIxbN9AZzmQ=\" >\n";


	$Htmldata .= "\n";
	$Htmldata .= "<frameset rows=\"0,*\" border=\"0\" framespacing=\"0\" frameborder=\"NO\">\n";
	$Htmldata .= "<frame src=\"$PC_Refurladr\" name=\"top\" scrolling=\"NO\" noresize marginwidth=\"0\" marginheight=\"0\"> \n";
	$Htmldata .= "<frame src=\"anetmatlink.php\" name=\"bottom\" noresize>\n";
	$Htmldata .= "</frameset>\n";
	$Htmldata .= "<noframes>\n";

	$Htmldata .= "</html>\n";
	$Htmldata .= "</noframes>\n";
	$Htmldata .= "</HTML>\n";


	##データページ（データ分ループして作成します。）
	$Fnam= "index.htm";
	open (OUTFILE,">$PCMOJPATH/$Fnam") or die "Can't make serverside file!\n";
	print OUTFILE $Htmldata;
	close(OUTFILE);
	# パーミッションを変更 
	chmod (0666, "$PCMOJPATH/$Fnam"); 



	$Htmldata = '';

	$Htmldata .= "<HTML>\n";
	$Htmldata .= "<HEAD>\n";
	$Htmldata .= "<TITLE>at+link専用サーバ・サービス:割引きサービス希望の方はこちらから</TITLE>\n";
	$Htmldata .= "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	$Htmldata .= "\n";

#	$Htmldata .= "<meta name=\"description\" content=\"専用レンタルサーバーをご利用なら、ここがお勧めです。無償ソ\フトインストールあり。\">\n";
#	$Htmldata .= "<meta name=\"keywords\" content=\"専用レンタルサーバー,レンタルサーバー,at-link,AT-LINK,サーバー,ドメイン取得,アイネットマコト,高速レンタルサーバー,サーバ,開発,インターネット,サポート,インストール,\">\n";

	$Htmldata .= "<meta name=\"description\" content=\"専用レンタルサーバーならお勧め。割引きの方法はアイネットマコトのページから。\">\n";
	$Htmldata .= "<meta name=\"keywords\" content=\"専用レンタルサーバー,レンタルサーバー,at-link,AT-LINK,at+link,at,link,割引,格安,お得,サーバー,ドメイン取得,アイネットマコト,高速レンタルサーバー,サーバ,開発,インターネット,サポート,インストール,\">\n";

	$Htmldata .= "<meta name=\"verify-v1\" content=\"1nHbfTyFDzUXsjZNUfevAWoYopKegqwVBIxbN9AZzmQ=\" >\n";

	$Htmldata .= "\n";
	$Htmldata .= "<frameset rows=\"0,*\" border=\"0\" framespacing=\"0\" frameborder=\"NO\">\n";
	$Htmldata .= "<frame src=\"$PC_Refurladr\" name=\"top\" scrolling=\"NO\" noresize marginwidth=\"0\" marginheight=\"0\"> \n";
	$Htmldata .= "<frame src=\"anetmatlink.php\" name=\"bottom\" noresize>\n";
	$Htmldata .= "</frameset>\n";
	$Htmldata .= "<noframes>\n";

	$Htmldata .= "</html>\n";
	$Htmldata .= "</noframes>\n";
	$Htmldata .= "</HTML>\n";


	##データページ（データ分ループして作成します。）
	$Fnam= "index.html";
	open (OUTFILE,">$PCMOJPATH/$Fnam") or die "Can't make serverside file!\n";
	print OUTFILE $Htmldata;
	close(OUTFILE);
	# パーミッションを変更 
	chmod (0666, "$PCMOJPATH/$Fnam"); 



	$Htmldata = '';

	$Htmldata .= "<html>\n";
	$Htmldata .= "<head>\n";
	$Htmldata .= "<title>at+link専用サーバ・サービス:割引きサービス希望の方はこちらから</title>\n";
	$Htmldata .= "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
	$Htmldata .= "\n";

#	$Htmldata .= "<meta name=\"description\" content=\"専用レンタルサーバーをご利用なら、ここがお勧めです。無償ソ\フトインストールあり。\">\n";
#	$Htmldata .= "<meta name=\"keywords\" content=\"専用レンタルサーバー,レンタルサーバー,at-link,AT-LINK,サーバー,ドメイン取得,アイネットマコト,高速レンタルサーバー,サーバ,開発,インターネット,サポート,インストール,\">\n";

	$Htmldata .= "<meta name=\"description\" content=\"専用レンタルサーバーならお勧め。割引きの方法はアイネットマコトのページから。\">\n";
	$Htmldata .= "<meta name=\"keywords\" content=\"専用レンタルサーバー,レンタルサーバー,at-link,AT-LINK,at+link,at,link,割引,格安,お得,サーバー,ドメイン取得,アイネットマコト,高速レンタルサーバー,サーバ,開発,インターネット,サポート,インストール,\">\n";

	$Htmldata .= "<meta name=\"verify-v1\" content=\"1nHbfTyFDzUXsjZNUfevAWoYopKegqwVBIxbN9AZzmQ=\" >\n";

	$Htmldata .= "\n";
	$Htmldata .= "		<style media=\"screen\" type=\"text/css\">\n";
	$Htmldata .= "  <!--\n";
	$Htmldata .= "body { color: black; font-size: 12px ;}\n";
	$Htmldata .= "td { color: black; font-size: 12px ;}\n";
	$Htmldata .= "a { color: blue; font-size: 12px; text-decoration: none ;}\n";
	$Htmldata .= "a:hover { color: #FF0000; font-size: 12px; text-decoration: underline ;}\n";
	$Htmldata .= "  -->\n";
	$Htmldata .= "</style>\n";
	$Htmldata .= "\n";
	$Htmldata .= "\n";
	$Htmldata .= "</head>\n";
	$Htmldata .= "<body  bgcolor=\"#666666\">\n";
	$Htmldata .= "<font color=\"#FFFFFF\" size=\"2\">8,000台超の運用管理実績を誇る No.1 専用ホスティングAT-LINK 専用サーバ・サービス\n";
	$Htmldata .= "</font>\n";
	$Htmldata .= "</font>\n";
	$Htmldata .= "</body>\n";
	$Htmldata .= "</html>\n";


	##データページ（データ分ループして作成します。）
	$Fnam= "anetmatlink.htm";
	open (OUTFILE,">$PCMOJPATH/$Fnam") or die "Can't make serverside file!\n";
	print OUTFILE $Htmldata;
	close(OUTFILE);
	# パーミッションを変更 
	chmod (0666, "$PCMOJPATH/$Fnam"); 



	$Htmldata = '';

$Htmldata .= '<?php'."\n";

	$Htmldata .= 'echo "<HTML>\n";'."\n";
	$Htmldata .= 'echo "<HEAD>\n";'."\n";
	$Htmldata .= 'echo "<TITLE>at+link専用サーバ・サービス:割引きサービス希望の方はこちらから</TITLE>\n";'."\n";
	$Htmldata .= 'echo "<meta http-equiv=\\"Content-Type\\" content=\\"text/html; charset=Shift_JIS\\">\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";

#	$Htmldata .= 'echo "<meta name=\\"description\\" content=\\"専用レンタルサーバーをご利用なら、ここがお勧めです。無償ソ\フトインストールあり。\\">\n";'."\n";
#	$Htmldata .= 'echo "<meta name=\\"keywords\\" content=\\"専用レンタルサーバー,レンタルサーバー,at-link,AT-LINK,サーバー,ドメイン取得,アイネットマコト,高速レンタルサーバー,サーバ,開発,インターネット,サポート,インストール,\\">\n";'."\n";

	$Htmldata .= 'echo "<meta name=\\"description\\" content=\\"専用レンタルサーバーをご利用なら、ここがお勧めです。無償ソ\フトインストールあり。\\">\n";'."\n";
	$Htmldata .= 'echo "<meta name=\\"keywords\\" content=\\"専用レンタルサーバー,レンタルサーバー,at-link,AT-LINK,at+link,at,link,割引,格安,お得,サーバー,ドメイン取得,アイネットマコト,高速レンタルサーバー,サーバ,開発,インターネット,サポート,インストール,\\">\n";'."\n";

	$Htmldata .= 'echo "<meta name=\\"verify-v1\\" content=\\"1nHbfTyFDzUXsjZNUfevAWoYopKegqwVBIxbN9AZzmQ=\\" >\n";'."\n";

	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<frameset rows=\\"0,*\\" border=\\"0\\" framespacing=\\"0\\" frameborder=\\"NO\\">\n";'."\n";
	$Htmldata .= 'echo "<frame src=\\"$PC_Refurladr\\" name=\\"top\\" scrolling=\\"NO\\" noresize marginwidth=\\"0\\" marginheight=\\"0\\"> \n";'."\n";
	$Htmldata .= 'echo "<frame src=\\"anetmatlink.php\\" name=\\"bottom\\" noresize>\n";'."\n";
	$Htmldata .= 'echo "</frameset>\n";'."\n";
	$Htmldata .= 'echo "<noframes>\n";'."\n";

	$Htmldata .= 'echo "</html>\n";'."\n";
	$Htmldata .= 'echo "</noframes>\n";'."\n";
	$Htmldata .= 'echo "</HTML>\n";'."\n";


	##データページ（データ分ループして作成します。）
	$Fnam= "index.htm";
	open (OUTFILE,">$PCMOJPATH/$Fnam") or die "Can't make serverside file!\n";
	print OUTFILE $Htmldata;
	close(OUTFILE);
	# パーミッションを変更 
	chmod (0666, "$PCMOJPATH/$Fnam"); 


$Htmldata .= '?>'."\n";



	##データページ（データ分ループして作成します。）
	$Fnam= "index.php";
	open (OUTFILE,">$PCMOJPATH/$Fnam") or die "Can't make serverside file!\n";
	print OUTFILE $Htmldata;
	close(OUTFILE);
	# パーミッションを変更 
	chmod (0666, "$PCMOJPATH/$Fnam"); 






	$Htmldata = '';

$Htmldata .= '<?php'."\n";
$Htmldata .= 'echo "<HTML>\n";'."\n";
$Htmldata .= 'echo "<HEAD>\n";'."\n";
$Htmldata .= 'echo "<TITLE>at+link専用サーバ・サービス:割引きサービス希望の方はこちらから</TITLE>\n";'."\n";
##$Htmldata .= 'echo "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";'."\n";
$Htmldata .= 'echo "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";'."\n";
#$Htmldata .= 'echo "<META HTTP-EQUIV=\"refresh\" CONTENT=\"0;URL= $PC_Refurladr\">\n";'."\n";
#$Htmldata .= 'echo "<meta name=\"description\" content=\"専用レンタルサーバーをご利用なら、ここがお勧めです。無償ソフトインストールあり。\">\n";'."\n";
#$Htmldata .= 'echo "<meta name=\"keywords\" content=\"専用レンタルサーバー,レンタルサーバー,at-link,AT-LINK,at+link,at,link,サーバー,ドメイン取得,アイネットマコト,高速レンタルサーバー,サーバ,開発,インターネット,サポート,インストール,\">\n";'."\n";

$Htmldata .= 'echo "<meta name=\"description\" content=\"専用レンタルサーバーならお勧め。割引きの方法はアイネットマコトのページから。\">\n";'."\n";
$Htmldata .= 'echo "<meta name=\"keywords\" content=\"専用レンタルサーバー,レンタルサーバー,at-link,AT-LINK,at+link,at,link,割引,格安,お得,サーバー,ドメイン取得,アイネットマコト,高速レンタルサーバー,サーバ,開発,インターネット,サポート,インストール,\">\n";'."\n";

$Htmldata .= 'echo "<meta name=\"verify-v1\" content=\"1nHbfTyFDzUXsjZNUfevAWoYopKegqwVBIxbN9AZzmQ=\" >\n";'."\n";


$Htmldata .= 'echo "<link href=\"default.css\" type=\"text/css\" rel=\"stylesheet\" />\n";'."\n";


$Htmldata .= 'echo "</HEAD>\n";'."\n";

$Htmldata .= 'echo "<body leftmargin=\"0\" topmargin=\"0\">\n";'."\n";



########################### 挿入 20090827

	$Htmldata .= 'echo "<table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" height=\"100%\">\n";'."\n";
	$Htmldata .= 'echo "  <tr bgcolor=\"#6600FF\"> \n";'."\n";
	$Htmldata .= 'echo "    <td height=\"50\" align=\"left\" valign=\"top\"> \n";'."\n";
	$Htmldata .= 'echo "      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" bgcolor=\"#6600FF\">\n";'."\n";
	$Htmldata .= 'echo "        <tr bgcolor=\"#6600FF\"> \n";'."\n";
	$Htmldata .= 'echo "          <td width=\"100%\" height=\"50\" align=\"left\" valign=\"top\" bgcolor=\"#6600FF\"><img src=\"images/headcashbak.gif\"  ><img src=\"images/head2.gif\"  >\n";'."\n";
	$Htmldata .= 'echo "          </td>\n";'."\n";
	$Htmldata .= 'echo "        </tr>\n";'."\n";
	$Htmldata .= 'echo "      </table>\n";'."\n";
	$Htmldata .= 'echo "    </td>\n";'."\n";
	$Htmldata .= 'echo "  </tr>\n";'."\n";
	$Htmldata .= 'echo "  <tr align=\"center\" valign=\"middle\" bgcolor=\"#6600FF\"> \n";'."\n";
	$Htmldata .= 'echo "    <td height=\"100%\" valign=\"top\" bgcolor=\"#6600FF\"> \n";'."\n";
	$Htmldata .= 'echo "      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" height=\"100%\">\n";'."\n";
	$Htmldata .= 'echo "        <tr>\n";'."\n";
	$Htmldata .= 'echo "          <td width=\"100%\" align=\"center\" valign=\"top\" bgcolor=\"#6600FF\"> <br>\n";'."\n";
	$Htmldata .= 'echo "            <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\" bgcolor=\"#FFFFFF\" height=\"100%\">\n";'."\n";
	$Htmldata .= 'echo "              <tr> \n";'."\n";
	$Htmldata .= 'echo "                <td width=\"25\" height=\"25\">&nbsp;</td>\n";'."\n";
	$Htmldata .= 'echo "                <td>  </td>\n";'."\n";
	$Htmldata .= 'echo "                <td align=\"right\" width=\"25\" height=\"25\">&nbsp;</td>\n";'."\n";
	$Htmldata .= 'echo "              </tr>\n";'."\n";
	$Htmldata .= 'echo "              <tr> \n";'."\n";
	$Htmldata .= 'echo "                <td>  </td>\n";'."\n";
	$Htmldata .= 'echo "                <td width=\"100%\" height=\"100%\" align=\"left\" valign=\"top\">\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "	      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";'."\n";
	$Htmldata .= 'echo "	        <tr> \n";'."\n";
	$Htmldata .= 'echo "	          <td height=\"50\" align=\"left\" valign=\"top\" >\n";'."\n";
	$Htmldata .= 'echo "	<SCRIPT LANGUAGE=JavaScript1.1 type=\"text/javascript\" src=\"/ssl/ssljs.js\"> </SCRIPT>\n";'."\n";
	$Htmldata .= 'echo "	<NOSCRIPT>\n";'."\n";
	$Htmldata .= 'echo "	<form action=\"https://www.login.secomtrust.net/customer/customer/pfw/CertificationPage.do\" name=\"CertificationPageForm\" method=\"post\" target=\"_blank\" style=\"margin:0px;\"> \n";'."\n";
	$Htmldata .= 'echo "	<input type=\"image\" src=\"/ssl/B0019607.gif\" width=\"46\" height=\"88\" name=\"Sticker\" alt=\"クリックして証明書の内容をご確認ください\" oncontextmenu=\"return false\"> \n";'."\n";
	$Htmldata .= 'echo "	<input type=\"hidden\" name=\"Req_ID\" value=\"4320940814\">\n";'."\n";
	$Htmldata .= 'echo "	</form>\n";'."\n";
	$Htmldata .= 'echo "	</NOSCRIPT> \n";'."\n";
	$Htmldata .= 'echo "	        </td>\n";'."\n";
	$Htmldata .= 'echo "	        <td>\n";'."\n";
	$Htmldata .= 'echo "	<font color=\"#FF0000\" ><b>※このサイトは、at+link専用サーバ・サービス 代理店アイネットマコト が管理しているページです。<br />\n";'."\n";
	$Htmldata .= 'echo "	本サイトにて、キャッシュバックの流れのご説明と、申請を行う事ができます。是非、この機会にご利用ください。</b><br />\n";'."\n";
	$Htmldata .= 'echo "	</font>\n";'."\n";
	$Htmldata .= 'echo "	        </td>\n";'."\n";
	$Htmldata .= 'echo "	        </tr>\n";'."\n";
	$Htmldata .= 'echo "	      </table>\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "                  <!-- InstanceBeginEditable name=\"EditRegion3\" -->\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "<a href=\"#cash1\"><font size=\"2\" color=\"#666666\" ><b>1.キャッシュバックサービスとは？</b></font></a><br />\n";'."\n";
	$Htmldata .= 'echo "<a href=\"#cash2\"><font size=\"2\" color=\"#666666\" ><b>2.キャッシュバックサービスの流れ</b></font></a><br />\n";'."\n";
	$Htmldata .= 'echo "<a href=\"#cash3\"><font size=\"2\" color=\"#666666\" ><b>3.キャッシュバックサービスの申請をする</b></font></a><br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "<a name=\"cash1\">■</a><font size=\"4\" color=\"#666666\" ><b>1.キャッシュバックサービスとは？</b></font><br />\n";'."\n";
	$Htmldata .= 'echo "<img src=\"images/cashotoku.gif\"  ><br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "アイネットマコトのキャッシュバックサービスとは、at+link専用サーバ・サービスの月間利用料の一部をキャッシュで還元させて頂くサービスです。<br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "本サービスをご利用頂く事で、初期投資で費用のかかる部分の一部をお助けします。<br />\n";'."\n";
	$Htmldata .= 'echo "さらに、２年目以降もキャッシュバックサービスがあり、永続的なコストパフォーマンスに貢献します。<br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "<img src=\"images/cashotokusk.gif\"  ><br />\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "あのat+linkの専用サーバ・サービスが、もっとオトクに受けられるサービスとなっております。<br />\n";'."\n";
	$Htmldata .= 'echo "是非、この機会にご利用下さい。<br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "また、お申し込みが 1000件を超えてしまいますと、締め切らせて頂く場合もございますので、お早めにご検討されてください。<br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "<a name=\"cash2\">■</a><font size=\"4\" color=\"#666666\" ><b>2.キャッシュバックサービスの流れ</b></font><br />\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<img src=\"images/cash1bak.gif\"  ><br />\n";'."\n";
	$Htmldata .= 'echo "<img src=\"images/cashbak.gif\"  ><br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<img src=\"images/cash12bak.gif\"  ><br />\n";'."\n";
	$Htmldata .= 'echo "<img src=\"images/cashbak3.gif\"  ><br />\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "※at+link専用サーバ・サービス１台目利用のみに限ります。<br />\n";'."\n";
	$Htmldata .= 'echo "※at+link専用サーバ・サービス１台目利用が、代理店アイネットマコト経由での申し込みでなければ、キャッシュバックの対象となりません。<br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "※お客様お支払い後に、アイネットマコトよりお支払い金の一部をバックする形式です。<br />\n";'."\n";
	$Htmldata .= 'echo "※対象サーバ月間利用料が無料となりますサービスをお客様がご利用の場合は、対象サーバ月間利用料が無料期間中は対象となりません。<br />\n";'."\n";
	$Htmldata .= 'echo "※キャッシュバックは、６ヶ月以上ご利用実績のあるお客様に限ります。<br />\n";'."\n";
	$Htmldata .= 'echo "  このため、お客様には一旦所定のお支払い金額をat+link専用サーバ・サービスへ支払っていただき、<br />\n";'."\n";
	$Htmldata .= 'echo "  ご送金確認後にat+link専用サーバ・サービス代理店アイネットマコトよりお客様口座へキャッシュバックします。<br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "※at+link専用サーバ・サービスの月間利用料、または代理店手数料の見直しが発生いたしました場合は、キャッシュバック料金も見直しをさせて頂く場合がございます。<br />\n";'."\n";
	$Htmldata .= 'echo "※アイネットマコトのキャッシュバックサービスが適用されているサーバを解約なされた場合は、キャッシュバックは発生しません。<br />\n";'."\n";
	$Htmldata .= 'echo "※キャッシュバックの対象となるのは、申請頂いた以降の期間のお支払いに限ります。申請前に遡ってのお支払いに対してはキャッシュバック対象外となります。<br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<a name=\"cash3\">■</a><font size=\"4\" color=\"#666666\" ><b>3.キャッシュバックサービスの申請をする</b></font><br />\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<a href=\"http://www.at-link.ad.jp/\" target=\"_blank\" >\n";'."\n";
	$Htmldata .= 'echo "<img src=\"images/step1.gif\" border=\"0\" alt=\"ここをクリックして、at+linkへお申し込みをしてください。\" /><br />\n";'."\n";
	$Htmldata .= 'echo "</a>\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "<b>お客様にて、at+link専用サーバ・サービスへのお申し込み時に下記の代理店名の記入欄に「<font color=\"#FF0000\">アイネットマコト</font>」とご記入頂きます。</b><br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<a href=\"http://www.at-link.ad.jp/\" target=\"_blank\" >\n";'."\n";
	$Htmldata .= 'echo "<img src=\"images/atlinkmousirei2.gif\"  border=\"0\" alt=\"ここをクリックして、at+linkへお申し込みをしてください。\"  /><br />\n";'."\n";
	$Htmldata .= 'echo "</a>\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "上記の記入欄は、申し込みの手続きを進めていく過程で、終盤のほうで表示される項目です。<br />\n";'."\n";
	$Htmldata .= 'echo "上記のご記入が無いまま、お申し込みを完結されますと、キャッシュバックサービスは受けられなくなりますので、ご注意下さい。\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<a href=\"https://www.anetm.com/at/sinseiemail.htm\" target=\"_blank\" >\n";'."\n";
	$Htmldata .= 'echo "<img src=\"images/step2.gif\"  border=\"0\" alt=\"ここをクリックして、アイネットマコトへ申請してください。\"  /><br />\n";'."\n";
	$Htmldata .= 'echo "</a>\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "<b>お客様にて、アイネットマコトのキャッシュバックサービスへの申請時に下記の記入欄に、<font color=\"#FF0000\">キャッシュバックの送金先情報、および付帯情報</font>をご記入頂きます。</b><br />\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<a href=\"https://www.anetm.com/at/sinseiemail.htm\" target=\"_blank\" >\n";'."\n";
	$Htmldata .= 'echo "<img src=\"images/sinseiregallrei2.gif\"  border=\"0\" alt=\"ここをクリックして、アイネットマコトへ申請してください。\" /><br />\n";'."\n";
	$Htmldata .= 'echo "</a>\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<a href=\"https://www.anetm.com/at/sinseiemail.htm\" target=\"_blank\" >\n";'."\n";
	$Htmldata .= 'echo "こちらのページにございます申請フォームにも合わせてキャッシュバックサービスの申請を行って頂きます。<br />\n";'."\n";
	$Htmldata .= 'echo "</a>\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "お客様お支払いの月間利用料よりキャッシュバックさせて頂くサービスとなっております。<br />\n";'."\n";
	$Htmldata .= 'echo "<br />\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<font size=\"4\" color=\"#666666\" ><b>申請後は、キャッシュバックサービスの流れに沿って、お客様の御口座へ送金させて頂きます。</b></font><br />\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "<!-- InstanceEndEditable --></td>\n";'."\n";
	$Htmldata .= 'echo "                <td>  </td>\n";'."\n";
	$Htmldata .= 'echo "              </tr>\n";'."\n";
	$Htmldata .= 'echo "              <tr> \n";'."\n";
	$Htmldata .= 'echo "                <td width=\"25\" height=\"25\">&nbsp;</td>\n";'."\n";
	$Htmldata .= 'echo "                <td>  </td>\n";'."\n";
	$Htmldata .= 'echo "                <td align=\"right\" width=\"25\" height=\"25\">&nbsp;</td>\n";'."\n";
	$Htmldata .= 'echo "              </tr>\n";'."\n";
	$Htmldata .= 'echo "            </table>\n";'."\n";
	$Htmldata .= 'echo "          </td>\n";'."\n";
	$Htmldata .= 'echo "        </tr>\n";'."\n";
	$Htmldata .= 'echo "      </table>\n";'."\n";
	$Htmldata .= 'echo "    </td>\n";'."\n";
	$Htmldata .= 'echo "  </tr>\n";'."\n";
	$Htmldata .= 'echo "  <tr bgcolor=\"#6600FF\"> \n";'."\n";
	$Htmldata .= 'echo "    <td height=\"50\" align=\"left\" valign=\"bottom\"> \n";'."\n";
	$Htmldata .= 'echo "      <table width=\"100%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";'."\n";
	$Htmldata .= 'echo "        <tr bgcolor=\"#6600FF\"> \n";'."\n";
	$Htmldata .= 'echo "          <td width=\"100%\" bgcolor=\"#6600FF\">\n";'."\n";
	$Htmldata .= 'echo "<table width=\"90%\" border=\"0\" cellspacing=\"0\" cellpadding=\"0\">\n";'."\n";
	$Htmldata .= 'echo "  <tr > \n";'."\n";
	$Htmldata .= 'echo "    <td><font color=\"#FFFFFF\" size=\"2\">「本キャッシュバックサービス」の注意点</font></td>\n";'."\n";
	$Htmldata .= 'echo "  </tr>\n";'."\n";
	$Htmldata .= 'echo "  <tr > \n";'."\n";
	$Htmldata .= 'echo "    <td> <font size=\"2\" color=\"#FFFFFF\">●当サイトはアイネットマコトのオリジナルのキャッシュバックサービスです。お問い合わせは、<a href=\"https://www.anetm.com/at/info.htm\"><strong><font color=\"#FFFFFF\">こちら</font></strong></a>へお願い致します。 \n";'."\n";
	$Htmldata .= 'echo "      </font>\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "&nbsp;&nbsp;&nbsp;<a href=\"http://www.anetm.com/\" taeget=\"_blank\" ><font size=\"2\" color=\"#FFFFFF\">-- 会社概要 --</font></a>\n";'."\n";
	$Htmldata .= 'echo "\n";'."\n";
	$Htmldata .= 'echo "</td>\n";'."\n";
	$Htmldata .= 'echo "  </tr>\n";'."\n";
	$Htmldata .= 'echo "</table>\n";'."\n";
	$Htmldata .= 'echo "        <img src=\"images/futa.gif\" width=\"650\" height=\"50\">        <br>\n";'."\n";
	$Htmldata .= 'echo "</td>\n";'."\n";
	$Htmldata .= 'echo "        </tr>\n";'."\n";
	$Htmldata .= 'echo "      </table>\n";'."\n";
	$Htmldata .= 'echo "    </td>\n";'."\n";
	$Htmldata .= 'echo "  </tr>\n";'."\n";
	$Htmldata .= 'echo "</table>\n";'."\n";


























########################### 挿入 20090827


$Htmldata .= 'echo "</body>\n";'."\n";
$Htmldata .= 'echo "<br>\n";'."\n";
$Htmldata .= 'echo "</html>\n";'."\n";
$Htmldata .= 'echo "</noframes>\n";'."\n";
$Htmldata .= 'echo "</HTML>\n";'."\n";
$Htmldata .= '?>'."\n";



	##データページ（データ分ループして作成します。）
	$Fnam= "index.php";
##	$Fnam= "anetmatlink.php";
	open (OUTFILE,">$PCMOJPATH/$Fnam") or die "Can't make serverside file!\n";
	print OUTFILE $Htmldata;
	close(OUTFILE);
	# パーミッションを変更 
	chmod (0666, "$PCMOJPATH/$Fnam"); 









}
1;



sub GET_RSSDATA {

$getdata ='';
$putdata ='';

$get_rssdatahtml='';
$get_rssdataphp='';

$wrtflg=0;
##関数フラグ
$kansuflg=0;

$listcnt=0;
$dspflg=0;

	open (FH,"<$PistrREPLACE_FILE_MOTO");
	while (<FH>){
		$pdata=$_;

		if (index('0'.$pdata,"<div class=\"footer\" id=\"last\">")>0){
			$wrtflg=0;
		}


		if (index('0'.$pdata,"<li>")>0){
			$listcnt++;
			if ($listcnt >11){
				$dspflg=1;
			}
		}

if ($dspflg eq 0){

		if ($wrtflg == 1 or index('0'.$pdata,"<a href=\"index.html\">Index</a>")>0){
			$TMelmagx=$pdata;
			COV_WEBMAIL();

			Encode::from_to( $TMelmagx, "UTF8", "Shift_JIS", Encode::XMLCREF );

			#$Mcmcget='<a\s*href\s*=\".*\"\s*target\=\"\_top\"\s*\>';
			#$Mcmcput='<a href="$PC_Refurladr">';
			#$TMelmagx =~ s/$Mcmcget/$Mcmcput/g;

			#$Mcmcget='\<a[^\>]*\s*href\s*=\"[^\>]*\"\s*target\=\"\_top\"\s*\>';
			#$Mcmcput='<a href="$PC_Refurladr">';
			#$TMelmagx =~ s/$Mcmcget/$Mcmcput/g;

			$Mcmcget='\<a[^\>]*\s*href\s*=\"[^\>]*\"\s*target\=\"\_top\"\s*\>';
			$Mcmcput='.</a><a href="$PC_Refurladr">';
			$TMelmagx =~ s/($Mcmcget)/$1$Mcmcput/g;

			$get_rssdatahtml .= $TMelmagx;


			$TMelmagxphp=$TMelmagx;
			$TMelmagxphp=~ s/"/\\"/ig;
			$get_rssdataphp .= 'echo "'.$TMelmagxphp.'\n";'."\n";
			#print $TMelmagx;
		}

		if (index('0'.$pdata,"<h2>Updated Site List</h2>")>0){
			$wrtflg=3;
		}
		if (index('0'.$pdata,"</div>")>0 and $wrtflg==3){
			$wrtflg=1;
		}
		#if (index('0'.$pdata,"<body ")>0){
		#	$wrtflg=1;
		#}
}

		if (index('0'.$pdata,"</li>")>0){
			$dspflg=0;
		}


	}


}
1;
sub COV_WEBMAIL {

	######メールの内容は、改行\n などのコードを交えた情報も当然可能###


	##以下は、ワーク変数に取り込み、処理

	$WStrMelmagx=$TMelmagx;
	$WStrMelmagx1='';
	$WStrMelmagx2='';

	$Kseq=0;
	$Spoint=0;
	$TLength=length($WStrMelmagx);


	while(1) {
	    $Kseq++;
	    $SStr=substr($WStrMelmagx,$Spoint,1);
	    $SStr2=substr($WStrMelmagx,$Spoint,5);
	    $SLength=length($SStr);

	    if ($Spoint >= $TLength  ){
	        last;
	    }
	    $Spoint=$Spoint+$SLength;


	    $WStrMelmagx1='';

	    if ($SStr2 eq ' href' ){

	        #$Spoint=$Spoint+11;
	           $WStrMelmagx1.= $SStr;
	        $Spoint=$Spoint-1;
	        while(1) {
	            $Kseq++;
	            if ($Spoint >= $TLength  ){
	                last;
	            }
		if ($Kseq>20000){
			print " $Spoint 限界による異常終了 $TMelmagx $TLength\n";
			last;
		}

	            $Spoint=$Spoint+$SLength;
	            $SStr=substr($WStrMelmagx,$Spoint,1);

	            $SStr3=substr($WStrMelmagx,$Spoint,2);
	            if ($SStr eq ' ' or $SStr3 eq '　' or $SStr eq '>'){
	                last;
	            }

	            $WStrMelmagx1.= $SStr;

	        }

	  	  ##$Spoint=$Spoint+$SLength;
	            ##$WStrMelmagx1.= " taget=\"_top\" ".$SStr;
	            $WStrMelmagx1.= " target=\"_top\" ";

	        #$WStrMelmagx1.= $SStr."\n";

	    }else{


	        $WStrMelmagx1=$SStr;


	    }

	    $WStrMelmagx2 .= $WStrMelmagx1;

	}    


	$TMelmagx=$WStrMelmagx2;



}
1;
