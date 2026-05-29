#!/usr/bin/ruby -Ku

 
require 'openssl'
require 'socket'
 
print("start"<<"\n");

 #   device = ['デバイストークンのバイナリ値']
 #   devicestr = "bb0b64b77ebcac2092f6fe644d4db04e39d577c9228cf2187d8f87877aff8234"
 #   device = devicestr.unpack("H2")
 #   [ device ].pack("H*")

 #   array = []		#	=> []
 #   msg = []		#	=> []
    (msg = []) << "bb0b64b77ebcac2092f6fe644d4db04e39d577c9228cf2187d8f87877aff8234"
    device  = msg.pack("H*")

    socket = TCPSocket.new('gateway.sandbox.push.apple.com',2195)
#    socket = TCPSocket.new('gateway.push.apple.com',2195)
 

    context = OpenSSL::SSL::SSLContext.new('SSLv3')
    context.cert = OpenSSL::X509::Certificate.new(File.read('nj_dev_apns-dev.pem'))
    context.key  = OpenSSL::PKey::RSA.new(File.read('nj_dev_apns-dev-key-noenc.pem'))
#    context.cert = OpenSSL::X509::Certificate.new(File.read('mdm_nj_dev_apns-dev.pem'))
#    context.key  = OpenSSL::PKey::RSA.new(File.read('mdm_nj_dev_apns-dev-key-noenc.pem'))
 
    ssl = OpenSSL::SSL::SSLSocket.new(socket, context)
    ssl.connect
 
    payload = <<-EOS
{
//  "mdm":{"<PushMagic>"
  "{mdm":"<PushMagic>}"
  }
}
EOS

# print(device);
print ([device.size])

#    (message = []) << ['0'].pack('H') << [32].pack('n') << device.pack('H*') << [payload.size].pack('n') << payload
    (message = []) << ['0'].pack('H') << [32].pack('n') << device << [payload.size].pack('n') << payload
 
 
    ssl.write(message.join(''))
    ssl.close
    socket.close 
#print(message.join('')<<"\n");
print("OK!"<<"\n");
print(device);

