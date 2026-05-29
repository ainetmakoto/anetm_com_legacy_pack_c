#!/usr/local/bin/perl

##正解
$Hname='your name';
$Ybnno='000-0000';
$Birthdaynen='0000';
$Email='user@domain.com';
$Jtelno='000-00-0000';

##誤り（正解を確認する場合は、コメントにしてください）
#$Hname='';
#$Ybnno='';
#$Birthdaynen='';
#$Email='';
#$Jtelno='';

$Pass='a5.b';


if (sub_p16strlength($Hname) eq 0 ) {
    $InputErrMsg1 .= "あなたのハンドル名を入力してください。<br>\n";
}

if (sub_p16strlength($Ybnno) eq 0 ) {
    $InputErrMsg1 .= "あなたのお住まいの郵便番号を入力してください。<br>\n";
}

if (substr($Ybnno,3,1) eq '-' ) {
}else{
    $InputErrMsg1 .= "あなたのお住まいの郵便番号を正しく入力してください。<br>\n";
}

if ($Ybnno =~ /(.[0-9]*)\-(.[0-9]*)/)  {
}else{
    $InputErrMsg1 .= "あなたのお住まいの郵便番号を正しく入力してください。<br>\n";
}

if (sub_p16strlength($Birthdaynen) eq 4 ) {
}else{
    $InputErrMsg1 .= "あなたの生年月日（西暦）を４桁で入力してください。<br>\n";
}

if ( $Birthdaynen =~ /[^0-9]/ ) {
    $InputErrMsg1 .= "あなたの生年月日（西暦）を半角数字で入力してください。<br>\n";
}


if (sub_p16strlength($Email) eq 0 ) {
    $InputErrMsg1 .= "あなたのｅ‐ｍａｉｌアドレスを入力してください。<br>\n";
}

if ($Email =~ /(.*)\@(.*)\.(.*)/)  {
}else{
    $InputErrMsg1 .= "あなたのｅ‐ｍａｉｌアドレスを正しく入力してください。<br>\n";
}

if ($Email =~ /\,/)  {
    $InputErrMsg1 .= "あなたのｅ‐ｍａｉｌアドレスを正しく入力してください。<br>\n";
}


if (sub_p16strlength($Jtelno) eq 0 ) {
    $InputErrMsg1 .= "自宅電話番号を入力してください。<br>\n";
}

if ($Jtelno =~ /(.[0-9]*)\-(.[0-9]*)\-(.[0-9]*)/)  {
}else{
    $InputErrMsg1 .= "電話番号を正しく入力してください。<br>\n";
}


if (sub_p16strlength($Pass) eq 0 ) {
    $InputErrMsg1 .= "パスワードを入力してください。<br>\n";
}
if ($Pass =~ /[^a-zA-Z0-9]/)  {
    $InputErrMsg1 .= "パスワードを正しく入力してください。<br>\n";
}

print "Content-type: text/html\n\n";

print "<html><head>\n";
print "<meta http-equiv=\"Content-Type\" content=\"text/html; charset=Shift_JIS\">\n";
print "</head>\n";
print "<body>\n";
print "エラーメッセージ<br>\n";
print "$InputErrMsg1\n";
print "</body></html>\n";

exit;

sub sub_p16strlength {

	# サブルーチンで引数を受け取る
	my ($arg1) = @_;

	$arg1 = $arg1.'';

	return length($arg1);

}
1;
