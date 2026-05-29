<!-- navigation Start -->

        <!-- Navigation -->
        <nav class="navbar navbar-default navbar-static-top" role="navigation" style="margin-bottom: 0">
            <div class="navbar-header" style="background-color : #E6DFDB">
                <button type="button" class="navbar-toggle" data-toggle="collapse" data-target=".navbar-collapse">
                    <span class="sr-only">Toggle navigation</span>
                    <span class="icon-bar"></span>
                    <span class="icon-bar"></span>
                    <span class="icon-bar"></span>
                </button>
                <a class="navbar-brand" href="mmCenter.php?SC=dsp_centerjspotlist&<?PHP echo $linkdelimiter;?>"><img src="img/page/logo.png"><i class="fa fa-tags fa-fw"></i>本部コントロールパネル</a>
            </div>
            <!-- /.navbar-header -->

            <ul class="nav navbar-top-links navbar-right">
                <li class="dropdown">
                    <a class="dropdown-toggle" data-toggle="dropdown" href="#">
                        <i class="fa fa-user fa-fw"></i> <?PHP print $admin_name;?> <i class="fa fa-caret-down"></i>
                    </a>
                    <ul class="dropdown-menu dropdown-user">
                        <li><a href="centerlogout.php?action=logout&<?PHP echo $linkdelimiter;?>"><i class="fa fa-sign-out fa-fw"></i> Logout</a>
                        </li>
                    </ul>
                    <!-- /.dropdown-user -->
                </li>
                <!-- /.dropdown -->
            </ul>
            <!-- /.navbar-top-links -->

            <div class="navbar-default sidebar" role="navigation">
                <div class="sidebar-nav navbar-collapse">
                    <ul class="nav" id="side-menu">
                    
                        <li><a href="mmCenter.php?SC=dsp_centerjspotlist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-home fa-fw"></i>ホテル本部TOP</a></li>
<!--
                        <li><a href="mmCenter.php?SC=dsp_officehelpsclist_hibetu&<?PHP echo $linkdelimiter;?>"><i class="fa fa-calendar fa-fw"></i>スケジュール</a></li>
                        
                        <li><a href="mmCenter.php?SC=dsp_officehelplist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-user fa-fw"></i>介護スタッフ管理</a></li>

                        <li><a href="mmCenter.php?SC=dsp_officecustlist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-users fa-fw"></i>要介護者管理</a></li>

                        <li><a href="mmCenter.php?SC=dsp_officeanalist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-calculator fa-fw"></i>勤怠集計</a></li>

                        <li><a href="mmCenter.php?SC=dsp_officehelplistyoyaku&<?PHP echo $linkdelimiter;?>"><i class="fa fa-fax fa-fw"></i>介護予約</a></li>

                        <li><a href="mmCenter.php?SC=dsp_officelist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-building fa-fw"></i>支部一覧</a></li>
                        
                        <li><a href="mmCenter.php?SC=dsp_officereg&<?PHP echo $linkdelimiter;?>"><i class="fa fa-plus-square fa-fw"></i>支部登録</a></li>


                        <li><a href="mmCenter.php?SC=dsp_centerjspotsvstimelist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-user fa-fw"></i>ホテルサービスの登録</a></li>

                        <li><a href="mmCenter.php?SC=dsp_centerjspotsvstypelist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-user fa-fw"></i>ホテルタイプの登録</a></li>

            -->

                        <li><a href="mmCenter.php?SC=dsp_centerjspotlist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-user fa-fw"></i>ホテルの登録</a></li>


<!--
                        <li><a href="mmCenter.php?SC=dsp_centercenteroplist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-user fa-fw"></i>オペレータの登録</a></li>

                        <li><a href="mmCenter.php?SC=dsp_centerhelplist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-plus-square fa-fw"></i>お客様登録</a></li>
            -->
                        
                    </ul>
                </div>
                <!-- /.sidebar-collapse -->
            </div>
            <!-- /.navbar-static-side -->
        </nav>

<!-- navigation End -->
