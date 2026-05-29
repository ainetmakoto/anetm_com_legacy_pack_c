<!-- navigation Start -->

        <!-- Navigation -->
        <nav class="navbar navbar-default navbar-static-top" role="navigation" style="margin-bottom: 0">
            <div class="navbar-header">
                <button type="button" class="navbar-toggle" data-toggle="collapse" data-target=".navbar-collapse">
                    <span class="sr-only">Toggle navigation</span>
                    <span class="icon-bar"></span>
                    <span class="icon-bar"></span>
                    <span class="icon-bar"></span>
                </button>
                <a class="navbar-brand" href="mmAdmin.php?SC=dsp_centerlist&<?PHP echo $linkdelimiter;?>"><img src="img/page/logo.png"><span class="brand-title-admin"><i class="fa fa-tags fa-fw"></i>管理者コントロールパネル</span></a>
            </div>
            <!-- /.navbar-header -->

            <ul class="nav navbar-top-links navbar-right">
                <li class="dropdown">
                    <a class="dropdown-toggle" data-toggle="dropdown" href="#">
                        <i class="fa fa-user fa-fw"></i> <?PHP print $admin_name;?> <i class="fa fa-caret-down"></i>
                    </a>
                    <ul class="dropdown-menu dropdown-user">
                        <li><a href="adminlogout.php?action=logout&<?PHP echo $linkdelimiter;?>"><i class="fa fa-sign-out fa-fw"></i> Logout</a>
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
                    
                        <li><a href="mmAdmin.php?SC=dsp_centerlist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-home fa-fw"></i>管理者TOP</a></li>
                        
                        <li><a href="mmAdmin.php?SC=dsp_centerlist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-building-o fa-fw"></i>本部の一覧</a></li>
                        
                        <li><a href="mmAdmin.php?SC=dsp_centerreg&<?PHP echo $linkdelimiter;?>"><i class="fa fa-plus-square fa-fw"></i>本部の登録</a></li>

            <!--
                        <li><a href="mmAdmin.php?SC=dsp_adminoplist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-user fa-fw"></i>管理オペレータの登録</a></li>
            -->
                        <li><a href="mmAdmin.php?SC=dsp_adminoplist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-user-plus fa-fw"></i>システム管理者の登録</a></li>
                        
                    </ul>
                </div>
                <!-- /.sidebar-collapse -->
            </div>
            <!-- /.navbar-static-side -->
        </nav>

<!-- navigation End -->
