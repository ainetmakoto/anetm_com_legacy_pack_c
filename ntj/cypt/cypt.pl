#!/usr/bin/env perl
 
use strict;
use warnings;
 
use Digest::MD5 (); 
use MIME::Base64 (); 
use Crypt::CBC (); 
 
sub main {
    my $key = 'e8ffc7e56311679f12b6fc91aa77a5eb';           #Digest::MD5::md5_hex(time); ‚Æ‚©B
    my $cipher = Crypt::CBC->new(
        -key         => $key,
        -literal_key => 1,
        -cipher      => 'Crypt::OpenSSL::AES',
        -header      => 'none',
        -iv          => pack('C*', map {0x00} 1..16),
    );  


# 
#    ############## Request(decrypt) ##############
#    my $base64_text = "BhSJd4mRRJo+fGzpxIOUNg==";
#    my $cipher_text = MIME::Base64::decode_base64($base64_text);
#    my $plain_text  = $cipher->decrypt($cipher_text);
#    print "plain text for request : $plain_text\n";         # plain text for request : crypt text!!
#
 
    ############## Response(crypt) ##############

my $filename="a.pdf";
my $size;
my $bin;

open(FH,'<'.$filename);
flock(FH,1);
binmode(FH);
$size = read(FH,$bin,-s $filename);
close(FH);

    my $plain_text  = $bin;  ##"I'm hungry!";
    my $cipher_text = $cipher->encrypt($plain_text);
    my $base64_text = MIME::Base64::encode_base64($cipher_text);
    print "base64 text for response : $base64_text\n";      # base64 text for response : 72XrlydqnUzVrDfDE7ncnQ==


##my $filenameout="aout.pdf";
my $filenameout="bout.pdf";
open(FH,'>'.$filenameout);
#flock(FH,1);
##binmode(FH);
print FH $base64_text;
close(FH);

 
    return 0;            
}                        
 
exit main() unless caller;