#!/usr/local/bin/perl


#################################初期環境設定
#アクティブシステムメーカー Ver 1.00
# 作業用ディレクトリ
use FindBin qw($Dir);
$PCMOJPATH=$Dir;
#require "$PCMOJPATH/dom01.cgi";
#CAL_DOM01();

#copyright (c) アイネットマコト 2006/02/13 鶴丸 誠
#このソースは、上記著作権がすべての権利を有しています。
#商用・無償に関わらず、一切の転載転売を禁じます。
#################################初期環境設定



require "$PCMOJPATH/SUB/SUB.CGI";



#日本語
require "jcode.pl";
require 'UTIL.PL';
#use MIME::Lite;
#use MIME::Base64;

require "$PCMOJPATH/head01.cgi";
CAL_HEAD01();

require 'Jcode.pm';
#サーバのPerlがJcode.pmに未対応の場合は別途Jcode.pmを入手して require 'Jcode.pm';とします。
use LWP::UserAgent;
use Time::Local;

$svfile="tenki.htm";

$YasumiID=0;
$TenkiurlID="8520";
$Wezurl="http://weather.yahoo.co.jp/weather/jp/41/8520.html";


	SQL_CHK_WEZ6060_ALL();
	$sthmainwez=$sth;
	if ($intRet eq 0){
	}else{
		while($ref = $sthmainwez->fetchrow_hashref()) {

	        	$TenkiurlID = $ref->{'TENKIURLID'};
       			$Tenkiurlurl = $ref->{'TENKIURLURL'};
       			$Tenkiurlnam = $ref->{'TENKIURLNAM'};

			$Wezurl=$Tenkiurlurl;

			$url=$Wezurl;
			print "$VSystemID : $Tenkiurlnam :$Wezurl \n";
	
			if (length($url) eq 0){

			}else{
				TENKI_MAIN();
			}

  
		}

	}





	print "Content-type: text/html\n\n";
	print "<HTML>\n";
	print "<HEAD>\n";
	print "<TITLE>天気バッチ</TITLE>\n";
	print "</HEAD>\n";
	print "<body>\n";
	print "$now <br>\n";
	print "$ld_ave<br> \n";
	print "天気バッチ処理完了<br> \n";
	print "</body>\n";
	print "</HTML>\n";


exit;


sub TENKI_MAIN {


#$url='http://anetm.com/';

$weather_url=$url;

#ファイル日付が2時間以上前なら取り込みする
#接続する
#$ua=LWP::UserAgent->new();
#$req=new HTTP::Request->new("GET","$weather_url");
#$req->referer($weather_url);
#$res=$ua->request($req);

	$ua=new LWP::UserAgent;
	$req=new HTTP::Request GET =>$weather_url;
	$req->referer($weather_url);
	$res=$ua->request($req);

if($res->is_success){
	@body=split(/\n/,$res->content);
		foreach (@body){
			Jcode::convert(\$_,'sjis');
			$_=~ s/<\/[a-z]*>/$&\n/g;
			$_=~ s/<title>/\n$&/g;
			$_=~ s/&lt;br \/&gt;/<br>/g;
		}
	open(NOTE,">$PCMOJPATH/$svfile");
	print NOTE @body;
	close(NOTE);
}

$datahtm='';
foreach (@body){
	$datahtm .= $_."\n";
}

GET_TENKI();




}
1;



sub GET_TENKI {

$strREC=$datahtm;

                            $lngStrLen = length($strREC);
                            
                            #Debug.Print $strREC;
                            #Debug.Print;
                            $intCnt = 0;
    ##今日の天気
                            $intTENKIFLG = 0;

    
                            ##$PblngRet = index($strREC, '<!---MAIN_CONTENTS_table--->');
                            ##$intCnt = 28;

                            $PblngRet = index($strREC, '<table border=0 cellpadding=2 cellspacing=1 width=100%>');
                            $intCnt = 55;
                            
                            if ($PblngRet eq -1 ){
                            ##該当するものがなかった
                                $strDATE01 = "記載なし";
                            }else{
                            
                            
                                $lngStrLenCntS = $PblngRet + $intCnt;
                                
##今日の日付
                                $strDATE01 = "";
                                
                                ##$PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)), '<small>')+$lngStrLenCntS;
                                ##$intCnt = 7;

                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)), '<tr align=center><td><b>')+$lngStrLenCntS;
                                $intCnt = 24;

                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strDATE01 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq '</' ){
                                            last;
                                        }
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strDATE01 = $strDATE01.$str1REC;
                                        }
                                        
                                    }
                                }
                                

                                
                               
    
    ####今日の天気画像
                                $strTENKI01 = "";
                                $strTENKI01a = "";
                                $strTENKI01b = "";
    
    
                                ##$PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                ##$intCnt = 7;

                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<br>")+$lngStrLenCntS;
                                $intCnt = 4;
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strTENKI01 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                        
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                        
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strTENKI01 = $strTENKI01.$str1REC;
                                        }

                                    }
                            
                            
                            
                            
                            
                                }
                                
                            
                            
    ####今日の最高気温
    
    
                                $strKION01 = "";
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"最高気温（℃）[前日差]<br>")+$lngStrLenCntS;
                                ##$intCnt = 16;
                                $intCnt = 26;
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strKION01 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "[ " ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strKION01 = $strKION01.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                                
    ####今日の降水確率
    
    
                                $strKOSUI01 = "";
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"降水確率")+$lngStrLenCntS;
                                ##$intCnt = 4;
                                $intCnt = 8;
                                
                                $intFChkFlg = 0;
                                
                                $lngStrLenCntS = $PblngRet + $intCnt;
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;


			###12-18を参考にするため、ここでスキップしている
                                $lngStrLenCntS = $PblngRet + $intCnt;
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
                                $lngStrLenCntS = $PblngRet + $intCnt;
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
			###12-18を参考にするため、ここでスキップしている

                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strKOSUI01 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strKOSUI01 = $strKOSUI01.$str1REC;
                                        }
                                        
                                        
                                    }
                            
                                }
                                
                                
                               #$PblngRet = index($strREC, "<!---MAIN_CONTENTS_table--->");
                               #$intCnt = 28;
                              
                                
            ####明日の日付
                                $strDATE02 = "";
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<tr align=center><td><b>")+$lngStrLenCntS;
                                $intCnt = 24;
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strDATE02 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                        
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strDATE02 = $strDATE02.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                                
                            
                                
                                
                                
    ####明日の天気画像
                                $strTENKI02 = "";
                                $strTENKI02a = "";
                                $strTENKI02b = "";
                                $intTENKIFLG = 0;
    
    
                                ##$PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                ##$intCnt = 7;

                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<br>")+$lngStrLenCntS;
                                $intCnt = 4;
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strTENKI02 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strTENKI02 = $strTENKI02.$str1REC;
                                        }
                                        
                                    }
                            
                            
                            
                            
                            
                                }
                                
                            
    ####明日の最高気温
    
    
                                $strKION02 = "";
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"最高気温（℃）[前日差]<br>")+$lngStrLenCntS;
                                ##$intCnt = 16;
                                $intCnt = 26;
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strKION02 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "[ " ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strKION02 = $strKION02.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                                
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
    ####明日の降水確率
    
    
                                $strKOSUI02 = "";
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"降水確率")+$lngStrLenCntS;
                                ##$intCnt = 4;
                                $intCnt = 8;
                                
                                $intFChkFlg = 0;
                                $lngStrLenCntS = $PblngRet + $intCnt;
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strKOSUI02 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strKOSUI02 = $strKOSUI02.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                            
                            
                            
                            
                            
                            
                            
                            }
                            
                            
    
                
##週間
                            
                            
                            
                            $PblngRet = index($strREC, "<!---週間の天気--->");
                            ##$intCnt = 14;
                            $intCnt = 19;
                           
                            if ($PblngRet eq -1 ){
                            ##該当するものがなかった
                                $strDATE03 = "記載なし";
                            }else{
                            
                                $lngStrLenCntS = $PblngRet + $intCnt;
                                
                                
#'##３日目の日付
                                $strDATE03 = "";
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<td bgcolor=\"#e9eefd\" width=15%><small>")+$lngStrLenCntS;
                                $intCnt = 39;
 
                               
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strDATE03 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 4) eq "<br>" ){
                                            last;
                                        }
                                        
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strDATE03 = $strDATE03.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                                
                            
###４日目の日付
                                $strDATE04 = "";
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<td bgcolor=\"#e9eefd\" width=15%><small>")+$lngStrLenCntS;
                                $intCnt = 39;
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strDATE04 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 4) eq "<br>" ){
                                            last;
                                        }
                                        
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strDATE04 = $strDATE04.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                                
                            
#'##５日目の日付
                                $strDATE05 = "";
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<td bgcolor=\"#e9eefd\" width=15%><small>")+$lngStrLenCntS;
                                $intCnt = 39;
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strDATE05 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 4) eq "<br>" ){
                                            last;
                                        }
                                        
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strDATE05 = $strDATE05.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                                
                            
#'##６日目の日付
                                $strDATE06 = "";
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<td bgcolor=\"#e9eefd\" width=15%><small>")+$lngStrLenCntS;
                                $intCnt = 39;
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strDATE06 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 4) eq "<br>" ){
                                            last;
                                        }
                                        
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strDATE06 = $strDATE06.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                                
                            
#'##７日目の日付
                                $strDATE07 = "";
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<td bgcolor=\"#e9eefd\" width=15%><small>")+$lngStrLenCntS;
                                $intCnt = 39;
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strDATE07 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 4) eq "<br>" ){
                                            last;
                                        }
                                        
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strDATE07 = $strDATE07.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                                
                            
                           
                            
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
                                
                                $intFChkFlg = 0;
                                $lngStrLenCntS = $PblngRet + $intCnt;
                                
                            
                            
                            
##３日目の天気

                            
                            
                            
                                $strTENKI03 = "";
                                $strTENKI03a = "";
                                $strTENKI03b = "";
                                $intTENKIFLG = 0;
    
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
                                
                                $intFChkFlg = 0;
                                $lngStrLenCntS = $PblngRet + $intCnt;
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
    
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strTENKI03 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                        
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strTENKI03 = $strTENKI03.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                            
                            
                            
                            
                            
                            
                            
                            
                            
##４日目の天気

                            
                                $strTENKI04 = "";
                                $strTENKI04a = "";
                                $strTENKI04b = "";
                                $intTENKIFLG = 0;
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strTENKI04 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                        
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strTENKI04 = $strTENKI04.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                            
                            
                            
                            
##５日目の天気

                            
                                $strTENKI05 = "";
                                $strTENKI05a = "";
                                $strTENKI05b = "";
                                $intTENKIFLG = 0;
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strTENKI05 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                        
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strTENKI05 = $strTENKI05.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                            
                            
                            
                            
                            
##６日目の天気

                            
                                $strTENKI06 = "";
                                $strTENKI06a = "";
                                $strTENKI06b = "";
                                $intTENKIFLG = 0;
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strTENKI06 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                        
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strTENKI06 = $strTENKI06.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                            
                            
##７日目の天気

                            
                                $strTENKI07 = "";
                                $strTENKI07a = "";
                                $strTENKI07b = "";
                                $intTENKIFLG = 0;
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strTENKI07 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                        
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strTENKI07 = $strTENKI07.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                            
                            
                            
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
                                
                                $intFChkFlg = 0;
                                $lngStrLenCntS = $PblngRet + $intCnt;
                            
                            
##３日目の気温
                                $strKION03 = "";
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"気温（℃）")+$lngStrLenCntS;
                                ##$intCnt = 5;
                                $intCnt = 10;
                                
                                $intFChkFlg = 0;
                                $lngStrLenCntS = $PblngRet + $intCnt;
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small><font color=\"#ff3300\">")+$lngStrLenCntS;
                                $intCnt = 29;
                                
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strKION03 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strKION03 = $strKION03.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                            
                            
##４日目の気温
                                $strKION04 = "";
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small><font color=\"#ff3300\">")+$lngStrLenCntS;
                                $intCnt = 29;
                                
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strKION04 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す;
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strKION04 = $strKION04.$str1REC;
                                        }
                                        
                                    }
                            
                                }



##５日目の気温
                                $strKION05 = "";
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small><font color=\"#ff3300\">")+$lngStrLenCntS;
                                $intCnt = 29;
                                
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strKION05 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strKION05 = $strKION05.$str1REC;
                                        }
                                        
                                    }
                            
                                }


                            
##６日目の気温
                                $strKION06 = "";
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small><font color=\"#ff3300\">")+$lngStrLenCntS;
                                $intCnt = 29;
                                
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strKION06 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strKION06 = $strKION06.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                            
##７日目の気温
                                $strKION07 = "";
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small><font color=\"#ff3300\">")+$lngStrLenCntS;
                                $intCnt = 29;
                                
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strKION07 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strKION07 = $strKION07.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                            
                            
                            
                            
##３日目の降水確率
                                $strKOSUI03 = "";
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"確率（％）")+$lngStrLenCntS;
                                ##$intCnt = 5;
                                $intCnt = 10;
                                
                                $intFChkFlg = 0;
                                $lngStrLenCntS = $PblngRet + $intCnt;
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
                                
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strKOSUI03 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strKOSUI03 = $strKOSUI03.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                            
                            
##４日目の降水確率
                                $strKOSUI04 = "";
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
                                
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strKOSUI04 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strKOSUI04 = $strKOSUI04.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                            
                            
##５日目の降水確率
                                $strKOSUI05 = "";
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
                                
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strKOSUI05 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strKOSUI05 = $strKOSUI05.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                            
                            
                            
                            
##６日目の降水確率
                                $strKOSUI06 = "";
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
                                
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strKOSUI06 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strKOSUI06 = $strKOSUI06.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                            
                            
                            
                            
                            
                            
##７日目の降水確率
                                $strKOSUI07 = "";
                                
                                $PblngRet = index((substr($strREC,$lngStrLenCntS, $lngStrLen)) ,"<small>")+$lngStrLenCntS;
                                $intCnt = 7;
                                
                                
                                if ($PblngRet eq -1 ){
                                ##該当するものがなかった
                                    $strKOSUI07 = "記載なし";
                                }else{
                                
                                    ##最初の日付を取り出します
                                    $lngStrLenCntS = $PblngRet + $intCnt;
                                    ##１つ戻す
                                    $lngStrLenCntS = $lngStrLenCntS - 1;
                                    
                                    
                                    while(1){
                                        
                                        $lngStrLenCntS = $lngStrLenCntS + 1;
                                        if ($lngStrLenCntS > $lngStrLen ){
                                            last;
                                        }
                                    
                                        $str1REC = substr($strREC, $lngStrLenCntS, 1);
                                        ##タイトルタグの終点だったら抜ける
                                        if (substr($strREC, $lngStrLenCntS, 2) eq "</" ){
                                            last;
                                        }
                                        
                                        if ($str1REC eq " " or $str1REC =~ /\n/ ){
                                        ##改行、スペース以外のみ連結許可
                                        }else{
                                            $strKOSUI07 = $strKOSUI07.$str1REC;
                                        }
                                        
                                    }
                            
                                }
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            
                            }
                            
                            
                        
                        
                        #}else{
                        ##URLなし
                        
                        
                        
                        #}
##もし、メールアドレスが不明な場合は、相手のサイトを参照して、メールアドレスをゲットする


$Fnam="wez.txt";

                        $intCnt = 0;
                        
                        
                        #1日目
                        $strTENKI = $strTENKI01;
                        $strTENKIa = "";
                        $strTENKIb = "";
                        $strDTL = "";
                        $strHARE = 0;
                        $strKUMO = 0;
                        $strAME = 0;
                        $strYUKI = 0;
                        $strKION = $strKION01;
                        $strKOSUI = $strKOSUI01;
                        
                        $strSTRYMD = $strDATE01;
                        
                        #intCnt = $intCnt + 1;
                        ##$PblngRet = GET_TENKISTR(strTENKI, $strHARE, $strKUMO, $strAME, $strYUKI)
                        GET_TENKISTR();

                        #日付を８桁の数字に変換します
                        #strSTRYMD = Format(strSTRYMD, "YYYYMMDD")
                        ##$strSTRYMD = Format(Date + $intCnt, "YYYYMMDD");


	$PistrADDDATE = $intCnt;
	COV_DATE();

	$Kyear = $cyear;
	$Kmon = $cmon;
	$Kmday = $cmday;
	$Khour = $chour;
	$Kmin = $cmin;
	$Ksec = $csec;


	$Kyear = substr($Kyear+10000,1,4);
	$Kmon = substr($Kmon+100,1,2);
	$Kmday = substr($Kmday+100,1,2);
	$Khour = substr($Khour+100,1,2);
	$Kmin = substr($Kmin+100,1,2);
	$Ksec = substr($Ksec+100,1,2);

    	$Kymd = $Kyear.$Kmon.$Kmday;
    	$Ktim = $Khour.':'.$Kmin.':'.$Ksec;

	$KStrweek= ('日','月','火','水','木','金','土')[&getDayOfWeek($Kyear,$Kmon,$Kmday)];


	$Ktim = '00000000';

	$strSTRYMD=$Kymd;
                        
                        
                        $strDTL = $strTENKI.":気温".$strKION."度".":降水確率".$strKOSUI."%";
                        
                        $strSQL = "update NWI_ODER_MST set HARE=".$strHARE.",KUMO=".$strKUMO.",AME=".$strAME.",YUKI=".$strYUKI.",OTHER='".$strDTL."'  where STRYMD='".$strSTRYMD."';";
                        
#１日目は降水確率が不明なので、やらないことになった
#                        print #lngFreeEMAILFile, $strSQL
                        
		$Strymd=$strSTRYMD;
                $Other=$strDTL;
                $Hare=$strHARE;
                $Kumo=$strKUMO;
                $Ame=$strAME;
                $Yuki=$strYUKI;
                $Kion=$strKION;
		$Kosui=$strKOSUI;
		$PistrTENKIURLID=$TenkiurlID;
		$PistrSTRYMD=$Strymd;
		SQL_CHK_WEZ6070_TENKIURLIDSTRYMD();
		if ($intRet eq 0){
			SQL_INS_WEZ6070_TENKIURLIDSTRYMD();
		}else{


			##降水確率が不明なときは、更新しない


			if ( $strKOSUI =~ /[^0-9]/ ) {
			##数字でない
			}else{
				SQL_UPD_WEZ6070_TENKIURLIDSTRYMD();
			}


		}
                        
                        
                        
                        
                        #2日目
                        $strTENKI = $strTENKI02;
                        $strTENKIa = "";
                        $strTENKIb = "";
                        $strDTL = "";
                        $strHARE = 0;
                        $strKUMO = 0;
                        $strAME = 0;
                        $strYUKI = 0;
                        $strKION = $strKION02;
                        $strKOSUI = $strKOSUI02;
                        
                        $strSTRYMD = $strDATE02;
                        
                        $intCnt = $intCnt + 1;
                        
                        ##$PblngRet = GET_TENKISTR(strTENKI, $strHARE, $strKUMO, $strAME, $strYUKI)
                        GET_TENKISTR();
                        
                        
                        #日付を８桁の数字に変換します
                        #strSTRYMD = Format(strSTRYMD, "YYYYMMDD")
                        #$strSTRYMD = Format(Date + $intCnt, "YYYYMMDD")

	$PistrADDDATE = $intCnt;
	COV_DATE();

	$Kyear = $cyear;
	$Kmon = $cmon;
	$Kmday = $cmday;
	$Khour = $chour;
	$Kmin = $cmin;
	$Ksec = $csec;


	$Kyear = substr($Kyear+10000,1,4);
	$Kmon = substr($Kmon+100,1,2);
	$Kmday = substr($Kmday+100,1,2);
	$Khour = substr($Khour+100,1,2);
	$Kmin = substr($Kmin+100,1,2);
	$Ksec = substr($Ksec+100,1,2);

    	$Kymd = $Kyear.$Kmon.$Kmday;
    	$Ktim = $Khour.':'.$Kmin.':'.$Ksec;

	$KStrweek= ('日','月','火','水','木','金','土')[&getDayOfWeek($Kyear,$Kmon,$Kmday)];


	$Ktim = '00000000';

	$strSTRYMD=$Kymd;
                        
                        
                        
                        $strDTL = $strTENKI.":気温".$strKION."度".":降水確率".$strKOSUI."%";
                        
                        $strSQL = "update NWI_ODER_MST set HARE=".$strHARE.",KUMO=".$strKUMO.",AME=".$strAME.",YUKI=".$strYUKI.",OTHER='".$strDTL."'  where STRYMD='".$strSTRYMD."';";
                        
        #print #lngFreeEMAILFile, $strSQL
#	open (OUTFILE,">$PCMOJPATH/tmp/$Fnam") or die "Can't make serverside file!\n";
#	print OUTFILE $strSQL."\n";
#	close(OUTFILE);
#	# パーミッションを変更 
#	chmod (0666, "$PCMOJPATH/tmp/$Fnam"); 
                        
#        $query=substr($strSQL,0,length($strSQL)-1);
#	$querysth = $objDbh->prepare($query) or die "Can't $query $objDbh->errstr\n";
#	$rv = $querysth->execute;
                        
		$Strymd=$strSTRYMD;
                $Other=$strDTL;
                $Hare=$strHARE;
                $Kumo=$strKUMO;
                $Ame=$strAME;
                $Yuki=$strYUKI;
                $Kion=$strKION;
		$Kosui=$strKOSUI;
		$PistrTENKIURLID=$TenkiurlID;
		$PistrSTRYMD=$Strymd;
		SQL_CHK_WEZ6070_TENKIURLIDSTRYMD();
		if ($intRet eq 0){
			SQL_INS_WEZ6070_TENKIURLIDSTRYMD();
		}else{
			SQL_UPD_WEZ6070_TENKIURLIDSTRYMD();
		}
                        
                        
                        
                        #3日目
                        $strTENKI = $strTENKI03;
                        $strTENKIa = "";
                        $strTENKIb = "";
                        $strDTL = "";
                        $strHARE = 0;
                        $strKUMO = 0;
                        $strAME = 0;
                        $strYUKI = 0;
                        $strKION = $strKION03;
                        $strKOSUI = $strKOSUI03;
                        
                        $strSTRYMD = $strDATE03;
                        
                        $intCnt = $intCnt + 1;
                        
                        ##$PblngRet = GET_TENKISTR(strTENKI, $strHARE, $strKUMO, $strAME, $strYUKI)
                        GET_TENKISTR();
                        
                        
                        #日付を８桁の数字に変換します
                        #strSTRYMD = Format(strSTRYMD, "YYYYMMDD")
                        #$strSTRYMD = Format(Date + $intCnt, "YYYYMMDD")


	$PistrADDDATE = $intCnt;
	COV_DATE();

	$Kyear = $cyear;
	$Kmon = $cmon;
	$Kmday = $cmday;
	$Khour = $chour;
	$Kmin = $cmin;
	$Ksec = $csec;


	$Kyear = substr($Kyear+10000,1,4);
	$Kmon = substr($Kmon+100,1,2);
	$Kmday = substr($Kmday+100,1,2);
	$Khour = substr($Khour+100,1,2);
	$Kmin = substr($Kmin+100,1,2);
	$Ksec = substr($Ksec+100,1,2);

    	$Kymd = $Kyear.$Kmon.$Kmday;
    	$Ktim = $Khour.':'.$Kmin.':'.$Ksec;

	$KStrweek= ('日','月','火','水','木','金','土')[&getDayOfWeek($Kyear,$Kmon,$Kmday)];


	$Ktim = '00000000';

	$strSTRYMD=$Kymd;
                        
                        
                        
                        $strDTL = $strTENKI.":気温".$strKION."度".":降水確率".$strKOSUI."%";
                        
                        $strSQL = "update NWI_ODER_MST set HARE=".$strHARE.",KUMO=".$strKUMO.",AME=".$strAME.",YUKI=".$strYUKI.",OTHER='".$strDTL."'  where STRYMD='".$strSTRYMD."';";
                        
#                        print #lngFreeEMAILFile, $strSQL
#	open (OUTFILE,">>$PCMOJPATH/tmp/$Fnam") or die "Can't make serverside file!\n";
#	print OUTFILE $strSQL."\n";
#	close(OUTFILE);
#	# パーミッションを変更 
#	chmod (0666, "$PCMOJPATH/tmp/$Fnam"); 
                        
#        $query=substr($strSQL,0,length($strSQL)-1);
#	$querysth = $objDbh->prepare($query) or die "Can't $query $objDbh->errstr\n";
#	$rv = $querysth->execute;
                        
		$Strymd=$strSTRYMD;
                $Other=$strDTL;
                $Hare=$strHARE;
                $Kumo=$strKUMO;
                $Ame=$strAME;
                $Yuki=$strYUKI;
                $Kion=$strKION;
		$Kosui=$strKOSUI;
		$PistrTENKIURLID=$TenkiurlID;
		$PistrSTRYMD=$Strymd;
		SQL_CHK_WEZ6070_TENKIURLIDSTRYMD();
		if ($intRet eq 0){
			SQL_INS_WEZ6070_TENKIURLIDSTRYMD();
		}else{
			SQL_UPD_WEZ6070_TENKIURLIDSTRYMD();
		}
                        
                        
                        
                        
                        
                        #4日目
                        $strTENKI = $strTENKI04;
                        $strTENKIa = "";
                        $strTENKIb = "";
                        $strDTL = "";
                        $strHARE = 0;
                        $strKUMO = 0;
                        $strAME = 0;
                        $strYUKI = 0;
                        $strKION = $strKION04;
                        $strKOSUI = $strKOSUI04;
                        
                        $strSTRYMD = $strDATE04;
                        
                        $intCnt = $intCnt + 1;
                        
                        
                        ##$PblngRet = GET_TENKISTR(strTENKI, $strHARE, $strKUMO, $strAME, $strYUKI)
                        GET_TENKISTR();
                        
                        #日付を８桁の数字に変換します
                        #strSTRYMD = Format(strSTRYMD, "YYYYMMDD")
                        #$strSTRYMD = Format(Date + $intCnt, "YYYYMMDD")


	$PistrADDDATE = $intCnt;
	COV_DATE();

	$Kyear = $cyear;
	$Kmon = $cmon;
	$Kmday = $cmday;
	$Khour = $chour;
	$Kmin = $cmin;
	$Ksec = $csec;


	$Kyear = substr($Kyear+10000,1,4);
	$Kmon = substr($Kmon+100,1,2);
	$Kmday = substr($Kmday+100,1,2);
	$Khour = substr($Khour+100,1,2);
	$Kmin = substr($Kmin+100,1,2);
	$Ksec = substr($Ksec+100,1,2);

    	$Kymd = $Kyear.$Kmon.$Kmday;
    	$Ktim = $Khour.':'.$Kmin.':'.$Ksec;

	$KStrweek= ('日','月','火','水','木','金','土')[&getDayOfWeek($Kyear,$Kmon,$Kmday)];


	$Ktim = '00000000';

	$strSTRYMD=$Kymd;
                        
                        
                        
                        $strDTL = $strTENKI.":気温".$strKION."度".":降水確率".$strKOSUI."%";
                        
                        $strSQL = "update NWI_ODER_MST set HARE=".$strHARE.",KUMO=".$strKUMO.",AME=".$strAME.",YUKI=".$strYUKI.",OTHER='".$strDTL."'  where STRYMD='".$strSTRYMD."';";
                        
#                        print #lngFreeEMAILFile, $strSQL
#	open (OUTFILE,">>$PCMOJPATH/tmp/$Fnam") or die "Can't make serverside file!\n";
#	print OUTFILE $strSQL."\n";
#	close(OUTFILE);
#	# パーミッションを変更 
#	chmod (0666, "$PCMOJPATH/tmp/$Fnam"); 
                        
#        $query=substr($strSQL,0,length($strSQL)-1);
#	$querysth = $objDbh->prepare($query) or die "Can't $query $objDbh->errstr\n";
#	$rv = $querysth->execute;
                        
		$Strymd=$strSTRYMD;
                $Other=$strDTL;
                $Hare=$strHARE;
                $Kumo=$strKUMO;
                $Ame=$strAME;
                $Yuki=$strYUKI;
                $Kion=$strKION;
		$Kosui=$strKOSUI;
		$PistrTENKIURLID=$TenkiurlID;
		$PistrSTRYMD=$Strymd;
		SQL_CHK_WEZ6070_TENKIURLIDSTRYMD();
		if ($intRet eq 0){
			SQL_INS_WEZ6070_TENKIURLIDSTRYMD();
		}else{
			SQL_UPD_WEZ6070_TENKIURLIDSTRYMD();
		}
                        
                        
                        
                        
                        #5日目
                        $strTENKI = $strTENKI05;
                        $strTENKIa = "";
                        $strTENKIb = "";
                        $strDTL = "";
                        $strHARE = 0;
                        $strKUMO = 0;
                        $strAME = 0;
                        $strYUKI = 0;
                        $strKION = $strKION05;
                        $strKOSUI = $strKOSUI05;
                        
                        $strSTRYMD = $strDATE05;
                        
                        $intCnt = $intCnt + 1;
                        
                        
                        ##$PblngRet = GET_TENKISTR(strTENKI, $strHARE, $strKUMO, $strAME, $strYUKI)
                        GET_TENKISTR();
                        
                        #日付を８桁の数字に変換します
                        #strSTRYMD = Format(strSTRYMD, "YYYYMMDD")
                        #$strSTRYMD = Format(Date + $intCnt, "YYYYMMDD")


	$PistrADDDATE = $intCnt;
	COV_DATE();

	$Kyear = $cyear;
	$Kmon = $cmon;
	$Kmday = $cmday;
	$Khour = $chour;
	$Kmin = $cmin;
	$Ksec = $csec;


	$Kyear = substr($Kyear+10000,1,4);
	$Kmon = substr($Kmon+100,1,2);
	$Kmday = substr($Kmday+100,1,2);
	$Khour = substr($Khour+100,1,2);
	$Kmin = substr($Kmin+100,1,2);
	$Ksec = substr($Ksec+100,1,2);

    	$Kymd = $Kyear.$Kmon.$Kmday;
    	$Ktim = $Khour.':'.$Kmin.':'.$Ksec;

	$KStrweek= ('日','月','火','水','木','金','土')[&getDayOfWeek($Kyear,$Kmon,$Kmday)];


	$Ktim = '00000000';

	$strSTRYMD=$Kymd;
                        
                        
                        
                        $strDTL = $strTENKI.":気温".$strKION."度".":降水確率".$strKOSUI."%";
                        
                        $strSQL = "update NWI_ODER_MST set HARE=".$strHARE.",KUMO=".$strKUMO.",AME=".$strAME.",YUKI=".$strYUKI.",OTHER='".$strDTL."'  where STRYMD='".$strSTRYMD."';";
                        
#                        print #lngFreeEMAILFile, $strSQL
#	open (OUTFILE,">>$PCMOJPATH/tmp/$Fnam") or die "Can't make serverside file!\n";
#	print OUTFILE $strSQL."\n";
#	close(OUTFILE);
#	# パーミッションを変更 
#	chmod (0666, "$PCMOJPATH/tmp/$Fnam"); 
                        
                        
#        $query=substr($strSQL,0,length($strSQL)-1);
#	$querysth = $objDbh->prepare($query) or die "Can't $query $objDbh->errstr\n";
#	$rv = $querysth->execute;
                        
                        
		$Strymd=$strSTRYMD;
                $Other=$strDTL;
                $Hare=$strHARE;
                $Kumo=$strKUMO;
                $Ame=$strAME;
                $Yuki=$strYUKI;
                $Kion=$strKION;
		$Kosui=$strKOSUI;
		$PistrTENKIURLID=$TenkiurlID;
		$PistrSTRYMD=$Strymd;
		SQL_CHK_WEZ6070_TENKIURLIDSTRYMD();
		if ($intRet eq 0){
			SQL_INS_WEZ6070_TENKIURLIDSTRYMD();
		}else{
			SQL_UPD_WEZ6070_TENKIURLIDSTRYMD();
		}
                        
                        
                        #6日目
                        $strTENKI = $strTENKI06;
                        $strTENKIa = "";
                        $strTENKIb = "";
                        $strDTL = "";
                        $strHARE = 0;
                        $strKUMO = 0;
                        $strAME = 0;
                        $strYUKI = 0;
                        $strKION = $strKION06;
                        $strKOSUI = $strKOSUI06;
                        
                        $strSTRYMD = $strDATE06;
                        
                        $intCnt = $intCnt + 1;
                        
                        
                        ##$PblngRet = GET_TENKISTR(strTENKI, $strHARE, $strKUMO, $strAME, $strYUKI)
                        GET_TENKISTR();
                        
                        #日付を８桁の数字に変換します
                        #strSTRYMD = Format(strSTRYMD, "YYYYMMDD")
                        #$strSTRYMD = Format(Date + $intCnt, "YYYYMMDD")


	$PistrADDDATE = $intCnt;
	COV_DATE();

	$Kyear = $cyear;
	$Kmon = $cmon;
	$Kmday = $cmday;
	$Khour = $chour;
	$Kmin = $cmin;
	$Ksec = $csec;


	$Kyear = substr($Kyear+10000,1,4);
	$Kmon = substr($Kmon+100,1,2);
	$Kmday = substr($Kmday+100,1,2);
	$Khour = substr($Khour+100,1,2);
	$Kmin = substr($Kmin+100,1,2);
	$Ksec = substr($Ksec+100,1,2);

    	$Kymd = $Kyear.$Kmon.$Kmday;
    	$Ktim = $Khour.':'.$Kmin.':'.$Ksec;

	$KStrweek= ('日','月','火','水','木','金','土')[&getDayOfWeek($Kyear,$Kmon,$Kmday)];


	$Ktim = '00000000';

	$strSTRYMD=$Kymd;
                        
                        
                        
                        $strDTL = $strTENKI.":気温".$strKION."度".":降水確率".$strKOSUI."%";
                        
                        $strSQL = "update NWI_ODER_MST set HARE=".$strHARE.",KUMO=".$strKUMO.",AME=".$strAME.",YUKI=".$strYUKI.",OTHER='".$strDTL."'  where STRYMD='".$strSTRYMD."';";
                        
#                        print #lngFreeEMAILFile, $strSQL
#	open (OUTFILE,">>$PCMOJPATH/tmp/$Fnam") or die "Can't make serverside file!\n";
#	print OUTFILE $strSQL."\n";
#	close(OUTFILE);
#	# パーミッションを変更 
#	chmod (0666, "$PCMOJPATH/tmp/$Fnam"); 
                        
                        
                        
#        $query=substr($strSQL,0,length($strSQL)-1);
#	$querysth = $objDbh->prepare($query) or die "Can't $query $objDbh->errstr\n";
#	$rv = $querysth->execute;
                        
		$Strymd=$strSTRYMD;
                $Other=$strDTL;
                $Hare=$strHARE;
                $Kumo=$strKUMO;
                $Ame=$strAME;
                $Yuki=$strYUKI;
                $Kion=$strKION;
		$Kosui=$strKOSUI;
		$PistrTENKIURLID=$TenkiurlID;
		$PistrSTRYMD=$Strymd;
		SQL_CHK_WEZ6070_TENKIURLIDSTRYMD();
		if ($intRet eq 0){
			SQL_INS_WEZ6070_TENKIURLIDSTRYMD();
		}else{
			SQL_UPD_WEZ6070_TENKIURLIDSTRYMD();
		}
                        
                        
                        #7日目
                        $strTENKI = $strTENKI07;
                        $strTENKIa = "";
                        $strTENKIb = "";
                        $strDTL = "";
                        $strHARE = 0;
                        $strKUMO = 0;
                        $strAME = 0;
                        $strYUKI = 0;
                        $strKION = $strKION07;
                        $strKOSUI = $strKOSUI07;
                        
                        $strSTRYMD = $strDATE07;
                        
                        $intCnt = $intCnt + 1;
                        
                        
                        ##$PblngRet = GET_TENKISTR(strTENKI, $strHARE, $strKUMO, $strAME, $strYUKI)
                        GET_TENKISTR();
                        
                        #日付を８桁の数字に変換します
                        #strSTRYMD = Format(strSTRYMD, "YYYYMMDD")
                        #$strSTRYMD = Format(Date + $intCnt, "YYYYMMDD")


	$PistrADDDATE = $intCnt;
	COV_DATE();

	$Kyear = $cyear;
	$Kmon = $cmon;
	$Kmday = $cmday;
	$Khour = $chour;
	$Kmin = $cmin;
	$Ksec = $csec;


	$Kyear = substr($Kyear+10000,1,4);
	$Kmon = substr($Kmon+100,1,2);
	$Kmday = substr($Kmday+100,1,2);
	$Khour = substr($Khour+100,1,2);
	$Kmin = substr($Kmin+100,1,2);
	$Ksec = substr($Ksec+100,1,2);

    	$Kymd = $Kyear.$Kmon.$Kmday;
    	$Ktim = $Khour.':'.$Kmin.':'.$Ksec;

	$KStrweek= ('日','月','火','水','木','金','土')[&getDayOfWeek($Kyear,$Kmon,$Kmday)];


	$Ktim = '00000000';

	$strSTRYMD=$Kymd;
                        
                        
                        
                        $strDTL = $strTENKI.":気温".$strKION."度".":降水確率".$strKOSUI."%";
                        
                        $strSQL = "update NWI_ODER_MST set HARE=".$strHARE.",KUMO=".$strKUMO.",AME=".$strAME.",YUKI=".$strYUKI.",OTHER='".$strDTL."'  where STRYMD='".$strSTRYMD."';";
                        
#                        print #lngFreeEMAILFile, $strSQL
#	open (OUTFILE,">>$PCMOJPATH/tmp/$Fnam") or die "Can't make serverside file!\n";
#	print OUTFILE $strSQL."\n";
#	close(OUTFILE);
#	# パーミッションを変更 
#	chmod (0666, "$PCMOJPATH/tmp/$Fnam"); 

#        $query=substr($strSQL,0,length($strSQL)-1);
#	$querysth = $objDbh->prepare($query) or die "Can't $query $objDbh->errstr\n";
#	$rv = $querysth->execute;

		$Strymd=$strSTRYMD;
                $Other=$strDTL;
                $Hare=$strHARE;
                $Kumo=$strKUMO;
                $Ame=$strAME;
                $Yuki=$strYUKI;
                $Kion=$strKION;
		$Kosui=$strKOSUI;
		$PistrTENKIURLID=$TenkiurlID;
		$PistrSTRYMD=$Strymd;
		SQL_CHK_WEZ6070_TENKIURLIDSTRYMD();
		if ($intRet eq 0){
			SQL_INS_WEZ6070_TENKIURLIDSTRYMD();
		}else{
			SQL_UPD_WEZ6070_TENKIURLIDSTRYMD();
		}
                        

}
1;



sub GET_TENKISTR {

        if ( $strTENKI eq  "晴"){
            $strHARE = 1;
        }elsif ( $strTENKI eq  "曇り"){
            $strKUMO = 1;
        }elsif ( $strTENKI eq  "雨"){
            $strAME = 1;
        }elsif ( $strTENKI eq  "雪"){
            $strYUKI = 1;
        
        }elsif ( $strTENKI eq  "暴風雨"){
            $strAME = 1;
            $strTENKI = "暴\風雨";
        }elsif ( $strTENKI eq  "暴風雪"){
            $strTENKI = "暴\風雪";
            $strYUKI = 1;
        
        }elsif ( $strTENKI eq  "晴後曇"){
            $strHARE = 1;
            $strKUMO = 2;
        }elsif ( $strTENKI eq  "晴後雨"){
            $strHARE = 1;
            $strAME = 2;
        }elsif ( $strTENKI eq  "晴後雪"){
            $strHARE = 1;
            $strYUKI = 2;
        }elsif ( $strTENKI eq  "曇後晴"){
            $strKUMO = 1;
            $strHARE = 2;
        }elsif ( $strTENKI eq  "曇後雨"){
            $strKUMO = 1;
            $strAME = 2;
        }elsif ( $strTENKI eq  "曇後雪"){
            $strKUMO = 1;
            $strYUKI = 2;
        }elsif ( $strTENKI eq  "雨後晴"){
            $strAME = 1;
            $strHARE = 2;
        }elsif ( $strTENKI eq  "雨後曇"){
            $strAME = 1;
            $strKUMO = 2;
        }elsif ( $strTENKI eq  "雨後雪"){
            $strAME = 1;
            $strYUKI = 2;
        }elsif ( $strTENKI eq  "雪後晴"){
            $strYUKI = 1;
            $strHARE = 2;
        }elsif ( $strTENKI eq  "雪後曇"){
            $strYUKI = 1;
            $strKUMO = 2;
        }elsif ( $strTENKI eq  "雪後雨"){
            $strYUKI = 1;
            $strAME = 2;
        
        }elsif ( $strTENKI eq  "晴時々曇"){
            $strHARE = 1;
            $strKUMO = 2;
        }elsif ( $strTENKI eq  "晴時々雨"){
            $strHARE = 1;
            $strAME = 2;
        }elsif ( $strTENKI eq  "晴時々雪"){
            $strHARE = 1;
            $strYUKI = 2;
        }elsif ( $strTENKI eq  "曇時々晴"){
            $strKUMO = 1;
            $strHARE = 2;
        }elsif ( $strTENKI eq  "曇時々雨"){
            $strKUMO = 1;
            $strAME = 2;
        }elsif ( $strTENKI eq  "曇時々雪"){
            $strKUMO = 1;
            $strYUKI = 2
        }elsif ( $strTENKI eq  "雨時々晴"){
            $strAME = 1;
            $strHARE = 2;
        }elsif ( $strTENKI eq  "雨時々曇"){
            $strAME = 1;
            $strKUMO = 2;
        }elsif ( $strTENKI eq  "雨時々雪"){
            $strAME = 1;
            $strYUKI = 2;
        }elsif ( $strTENKI eq  "雪時々晴"){
            $strYUKI = 1;
            $strHARE = 2;
        }elsif ( $strTENKI eq  "雪時々曇"){
            $strYUKI = 1;
            $strKUMO = 2;
        }elsif ( $strTENKI eq  "雪時々雨"){
            $strYUKI = 1;
            $strAME = 2;
        
        
        
        
        }elsif ( $strTENKI eq  "晴一時曇"){
            $strHARE = 1;
            $strKUMO = 2;
        }elsif ( $strTENKI eq  "晴一時雨"){
            $strHARE = 1;
            $strAME = 2;
        }elsif ( $strTENKI eq  "晴一時雪"){
            $strHARE = 1;
            $strYUKI = 2;
        }elsif ( $strTENKI eq  "曇一時晴"){
            $strKUMO = 1;
            $strHARE = 2;
        }elsif ( $strTENKI eq  "曇一時雨"){
            $strKUMO = 1;
            $strAME = 2;
        }elsif ( $strTENKI eq  "曇一時雪"){
            $strKUMO = 1;
            $strYUKI = 2;
        }elsif ( $strTENKI eq  "雨一時晴"){
            $strAME = 1;
            $strHARE = 2;
        }elsif ( $strTENKI eq  "雨一時曇"){
            $strAME = 1;
            $strKUMO = 2;
        }elsif ( $strTENKI eq  "雨一時雪"){
            $strAME = 1;
            $strYUKI = 2;
        }elsif ( $strTENKI eq  "雪一時晴"){
            $strYUKI = 1;
            $strHARE = 2;
        }elsif ( $strTENKI eq  "雪一時曇"){
            $strYUKI = 1;
            $strKUMO = 2;
        }elsif ( $strTENKI eq  "雪一時雨"){
            $strYUKI = 1;
            $strAME = 2;
        }else{
            $strHARE = 1;
	}

}
1;
