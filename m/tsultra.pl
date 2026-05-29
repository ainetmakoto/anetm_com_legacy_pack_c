package tsultra;
##############################################
#                              tsultra.pl ver1.0 　鶴田　誠
#
# Form でブラウザから送られてきたURL形式のデータを
# 　POST/GETにかかわらずワードごとにデコードするサブルーチンです。
# tsultra.pl は jcode.pl 等のライブラリと共にお使いください。
# 　(jcode.pl はデータファイルにJIS/EUC/S-JISコードが
# 　　混在しないように1種類にそろえる役目を果たします。)
#  POST/GET/ Decode subroutine
# Copyright(C) 1997 Tsuruta Makoto
# http://www.st.rim.or.jp/~mmm/
##############################################

sub forminport
{
    $mojiretsu = $_[0];
    $mojiretsu = 'euc' if ( $mojiretsu eq '' );
    local ($tempo, @group, $ans, $name, $value, %FOM);

    $ENV{'REQUEST_METHOD'} =~ tr/a-z/A-Z/;
    if ($ENV{'REQUEST_METHOD'} eq "POST")
    {read(STDIN, $tempo, $ENV{'CONTENT_LENGTH'});} 

    else
    {$tempo = $ENV{'QUERY_STRING'};}
    @group = split(/&/, $tempo);
    foreach $ans (@group)
    {($name, $value) = split(/=/, $ans);
        $value =~ tr/+/ /;
     $value =~ s/%(..)/pack("c", hex($1))/ge;

     &jcode'convert(*value, $mojiretsu);
     $FOM{$name} = $value;}
     %FOM;
}

sub main'cgiinit {%main'form = &forminport( @_ );}

1;  #RETURN TRUE