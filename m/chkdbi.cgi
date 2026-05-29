#!/usr/bin/perl --

use DBI;

my @drivers = DBI->available_drivers();

die "No drivers founf!\n" unless @drivers;

foreach my $driver (@drivers ) {
	print "Driver: $driver \n";
	eval{
		my @dataSources = DBI->data_sources( $driver );
			foreach my $dataSource ( @dataSources ){
			print "\tData Source is $dataSource\n";
		}
	};
	if ($@) {print "$@\n;"}
	print "\n";
}

exit;
