=== FILE ldb-49 ===
<<<PAGE appendix/tools.md>>>
# Công cụ

Liên kết đến các trình chỉnh sửa level (màn chơi), game hỗ trợ mod, engine và công cụ đồ họa khác nhau

Chúng tôi liệt kê cả các công cụ level design hiện đại lẫn cổ xưa:

* [**Engine game 3D hiện đại**](#modern-3d-game-engines)**:** các công cụ gợi ý cho những engine đa năng phổ biến hiện nay
* [**Game hỗ trợ mod (gợi ý)**](#moddable-games-recommended)**:** danh sách ngắn gọn các tựa game hỗ trợ mod dành cho việc làm level design "nghiêm túc"
* [**Game hỗ trợ mod (tất cả)**](#moddable-games-all)**:** danh sách đầy đủ các tựa game được biết là có công cụ mod
* ngoài ra còn có: [trình chỉnh sửa level 2D](#2d-level-editors), [công cụ đồ họa 3D](#3d-art-tools), [công cụ đồ họa 2D](#2d-art-tools) và [công cụ lập kế hoạch](#planning-tools) phổ biến trong ngành game

## Engine game 3D hiện đại

Các engine game ngày nay hiếm khi tích hợp sẵn công cụ level design theo mặc định, vì vậy hãy chuẩn bị tinh thần cài **plugin tùy chỉnh,** hoặc dùng một **công cụ bên ngoài** như [TrenchBroom](L184). Nhiều nhà phát triển cũng sử dụng [công cụ đồ họa 3D](#id-3d-art-tools) để làm [bộ module (modular kit)](L128).

Để biết thêm thông tin về các kỹ thuật dựng hình 3D và những đánh đổi đi kèm, hãy xem [Blockout (khối thô)](L4).

<table data-full-width="false"><thead><tr><th width="95.41620626151013">Engine </th><th width="280.2608695652174">Công cụ dựng hình 3D / plugin</th><th width="202">Scripting</th><th>Cộng đồng</th></tr></thead><tbody><tr><td><a href="https://godotengine.org/"><strong>Godot</strong></a></td><td><a href="https://github.com/func-godot/func_godot_plugin">Func_Godot</a>, <a href="https://github.com/blackears/cyclopsLevelBuilder">Cyclops</a>, <a href="https://docs.godotengine.org/en/stable/tutorials/3d/csg_tools.html">CSG</a></td><td><a href="https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/gdscript_basics.html">GDScript</a>, <a href="https://docs.godotengine.org/en/stable/tutorials/scripting/c_sharp/index.html">C#</a></td><td><a href="https://godotengine.org/community">Godot Community</a></td></tr><tr><td><a href="https://www.unrealengine.com/"><strong>Unreal</strong></a></td><td><a href="https://scytheeditor.com/"><strong>Scythe</strong></a>, <a href="https://docs.unrealengine.com/5.3/en-US/cubegrid-tool-in-unreal-engine/">CubeGrid</a>, <a href="https://docs.unrealengine.com/5.0/en-US/modeling-mode/">Modeling Mode</a></td><td><a href="https://docs.unrealengine.com/en-US/Engine/Blueprints/index.html">Blueprint</a></td><td><a href="https://unrealslackers.org/">Unreal Slackers Discord</a></td></tr><tr><td><a href="https://unity.com/"><strong>Unity</strong></a></td><td><a href="https://docs.unity3d.com/Packages/com.unity.probuilder@6.0/manual/index.html"><strong>ProBuilder</strong></a>, <a href="https://assetstore.unity.com/packages/tools/level-design/tremble-map-importer-277805">Tremble</a>, <a href="https://github.com/LogicalError/realtime-CSG-for-unity">RealtimeCSG</a></td><td>C#, <a href="https://docs.unity3d.com/Packages/com.unity.visualscripting@1.9/manual/index.html">Visual</a>, <a href="https://hutonggames.com/">Playmaker</a></td><td><a href="https://discord.com/invite/unity">Official Unity Discord</a></td></tr></tbody></table>

![ảnh chụp màn hình Godot v3.0, đang nhanh chóng nổi lên như một lựa chọn cộng đồng mã nguồn mở miễn phí phổ biến thay thế cho Unity và Unreal](IMG406)

## Game hỗ trợ mod (gợi ý)

Khi mod một tựa game, bạn được tái sử dụng đồ họa, âm thanh, code, và quan trọng nhất là thiết kế game cốt lõi cũng như các thông số đã được tinh chỉnh sẵn. **Chúng tôi cực lực khuyên bạn nên học level design thông qua việc làm mod.**

**Nhìn chung chúng tôi gợi ý Quake và Doom** vì những tựa game này có cộng đồng lớn và sôi nổi, công cụ miễn phí ổn định chạy đa nền tảng, cùng thiết kế đã được kiểm chứng.

<table data-full-width="false"><thead><tr><th width="112">Game</th><th width="215">Trình chỉnh sửa</th><th width="110">Chiến đấu</th><th width="152">Scripting</th><th>Cộng đồng</th></tr></thead><tbody><tr><td><strong>Quake 1</strong></td><td><a href="https://kristianduske.com/trenchbroom/">TrenchBroom</a> (<a href="https://andrewyoderdesign.blog/2019/06/08/so-you-want-to-learn-3d-level-design/">hướng dẫn</a>, <a href="https://www.youtube.com/watch?v=gONePWocbqA&#x26;list=PLgDKRPte5Y0AZ_K_PZbWbgBAEt5xf74aE">video</a>); <strong>xem</strong> <a href="https://book.leveldesignbook.com/appendix/resources/quake.md"><strong>tài nguyên Quake</strong></a></td><td>tĩnh</td><td>trực quan (<a href="https://quakewiki.org/wiki/Entity_guide">entity</a>) + code (<a href="https://quakewiki.org/wiki/QuakeC_tutorials">QC</a>)</td><td><a href="https://discord.gg/58XqmZM">QM Discord</a>, <br><a href="https://www.slipseer.com/index.php">Slipseer</a>, <a href="https://www.quaddicted.com">Quaddicted</a>, <a href="https://www.map-center.com/">Map-Center</a></td></tr><tr><td><strong>Doom</strong></td><td><a href="http://devbuilds.drdteam.org/doombuilder2-gzdb/">GZDoomBuilder</a>, <a href="http://slade.mancubus.net/">SLADE3</a> (<a href="https://eev.ee/blog/2015/12/19/you-should-make-a-doom-level-part-1/">hướng dẫn</a>)</td><td>tĩnh</td><td>code (<a href="https://zdoom.org/wiki/ACS">ACS</a>)</td><td><a href="https://www.doomworld.com/">Doomworld</a></td></tr><tr><td>Half-Life 2</td><td><a href="https://ficool2.github.io/HammerPlusPlus-Website/">Hammer++</a> (<a href="https://developer.valvesoftware.com/wiki/Source_SDK_2013">SDK 2013 SP</a> hoặc <a href="https://github.com/mapbase-source/source-sdk-2013/wiki">Mapbase</a>)</td><td>tĩnh / <a href="https://developer.valvesoftware.com/wiki/Standoffs">theo kịch bản</a></td><td>trực quan (<a href="https://developer.valvesoftware.com/wiki/Inputs_and_Outputs">I/O</a>)</td><td><a href="https://www.runthinkshootlive.com/">RTSL</a>, <a href="https://discord.gg/p2c6Mfa">MapLabs</a>, <a href="https://twhl.info/">TWHL</a></td></tr><tr><td>Counter-Strike 2</td><td>Hammer 2 (<a href="https://developer.valvesoftware.com/wiki/Counter-Strike_2_Workshop_Tools">wiki</a>, <a href="https://www.youtube.com/watch?v=UZxsTvPeD1M">video</a>)</td><td>PvP</td><td><a href="https://developer.valvesoftware.com/wiki/Counter-Strike_2_Workshop_Tools/Scripting">JavaScript</a></td><td><a href="https://www.mapcore.org/">Mapcore</a>, <a href="https://steamcommunity.com/workshop/browse/?appid=730">Steam</a></td></tr><tr><td>Portal 2</td><td><a href="https://developer.valvesoftware.com/wiki/Portal_2_Puzzle_Maker">Puzzle Maker</a> (trong game)</td><td>--</td><td>trực quan</td><td><a href="https://steamcommunity.com/app/620/workshop">Steam</a></td></tr><tr><td>Team Fortress 2</td><td><a href="https://ficool2.github.io/HammerPlusPlus-Website/">Hammer++ </a>(<a href="https://tf2maps.net/posts/299571/">hướng dẫn</a>)</td><td>PvP</td><td>trực quan (<a href="https://developer.valvesoftware.com/wiki/Inputs_and_Outputs">I/O</a>)</td><td><a href="https://tf2maps.net/">tf2maps</a></td></tr></tbody></table>

{% hint style="info" %}
Thiết lập [Chiến đấu](L29)

* **Tĩnh (Static):** kẻ địch đặt sẵn, kiểu arcade, "đặt đó là xong"
* **Theo kịch bản (Scripted)**: kẻ địch đặt sẵn với một số kiểm soát về hành vi AI
* **Động (Dynamic)**: một "đạo diễn" (director) cấp cao tự động quản lý kẻ địch
* **PvP**: chiến đấu xoay quanh những người chơi khác
  {% endhint %}

![ảnh chụp màn hình TrenchBroom, một trình chỉnh sửa level 3D dạng brush độc lập dành cho các engine game nền Quake](IMG407)

## Game hỗ trợ mod (tất cả)

Những tựa game hỗ trợ mod này KHÔNG nằm trong danh sách gợi ý của chúng tôi, vì một hoặc nhiều lý do sau:

* cộng đồng người chơi hoặc modder đã tàn lụi
* HOẶC quá cũ, không còn được hỗ trợ, lỗi hỏng, hoặc quá khổ sở khi dùng
* HOẶC bị ngành game coi là "không chính thống" (ngay cả khi ngành game sai lè)

Nhưng sự hào hứng của bạn mới là thứ quan trọng nhất. **Công cụ tốt nhất chính là bất cứ thứ gì bạn thực sự dùng để hoàn thành dự án.**

<table data-full-width="false"><thead><tr><th width="159">Game</th><th width="186">Trình chỉnh sửa</th><th width="116">Chiến đấu</th><th width="127">Scripting</th><th>Cộng đồng</th></tr></thead><tbody><tr><td>Call of Duty: Modern Warfare (2007)</td><td>CoD Radiant</td><td>tĩnh</td><td>trực quan</td><td>???</td></tr><tr><td>Call of Duty: Black Ops 3</td><td><a href="https://www.reddit.com/r/CODZombies/comments/58nbvq/black_ops_3_mod_tools_super_guide/">Radiant (BO3 Mod Tools</a>)</td><td>động (zombie)</td><td>code (<a href="https://www.reddit.com/r/CODZombies/comments/58nbvq/black_ops_3_mod_tools_super_guide/">GSC</a>)</td><td>???</td></tr><tr><td>Crysis 2</td><td>Sandbox 2 <a href="https://download.cnet.com/Crysis-2-Mod-SDK-v1-0/3000-7441_4-75452927.html">Mod SDK v1.0</a></td><td>tĩnh</td><td>???</td><td>???</td></tr><tr><td><a href="https://www.thedarkmod.com/">The Dark Mod</a></td><td><a href="https://www.darkradiant.net/">DarkRadiant</a> (<a href="http://wiki.thedarkmod.com/">wiki</a>)</td><td>tĩnh (lén lút)</td><td>code (<a href="https://wiki.thedarkmod.com/index.php?title=Scripting_basics">DoomScript</a>)</td><td><a href="https://forums.thedarkmod.com/index.php?/forum/54-tdm-editors-guild/">TDM Forums</a></td></tr><tr><td>Divinity: Original Sin 2</td><td>Divinity Engine 2 (<a href="https://docs.larian.game/Larian_guides">hướng dẫn</a>)</td><td>theo kịch bản (RPG)</td><td>code (<a href="https://docs.larian.game/Scripting">Osiris</a>, <a href="https://docs.larian.game/Osiris_Overview">hướng dẫn</a>)</td><td><a href="https://forums.larian.com/ubbthreads.php?ubb=postlist&#x26;Board=73&#x26;page=1">Larian Forums</a></td></tr><tr><td>Doom 3</td><td><a href="https://www.darkradiant.net/">DarkRadiant</a> (<a href="http://wiki.thedarkmod.com/">wiki</a>)</td><td>tĩnh</td><td>code (<a href="https://wiki.thedarkmod.com/index.php?title=Scripting_basics">DoomScript</a>)</td><td><a href="https://discord.gg/d52AHfFH">idtech4 Discord</a></td></tr><tr><td>DOOM (2016)</td><td><a href="https://snapwiki.doom.com/">SnapMap</a></td><td>tĩnh / động <a href="https://snapwiki.doom.com/index.php?title=AI_Conductors">(Conductor)</a></td><td>trực quan (các entity <a href="https://snapwiki.doom.com/index.php?title=Logic">Logic</a>)</td><td>trong game (<a href="https://snapwiki.doom.com/index.php?title=SnapHub">SnapHub</a>)</td></tr><tr><td>DOOM Eternal</td><td><a href="https://idstudio.idsoftware.com/">idStudio</a> (<a href="https://idstudio.idsoftware.com/category/getting-started">hướng dẫn</a>)</td><td>tĩnh / động (<a href="https://idstudio.idsoftware.com/gameplay/gameplay-framework/encounter-manager/create-an-encounter">Encounter Manager</a>)</td><td>trực quan (<a href="https://idstudio.idsoftware.com/gameplay/gameplay-framework/logic-designer/index">Logic Designer</a>)</td><td><a href="https://discord.gg/DOOM">Discord chính thức</a></td></tr><tr><td>Fallout 4</td><td><a href="https://www.creationkit.com/">Creation Kit</a></td><td>tĩnh</td><td>code (Papyrus)</td><td><a href="https://www.nexusmods.com/fallout4/">NexusMods</a></td></tr><tr><td>Far Cry 5</td><td>trong game</td><td>tĩnh</td><td>trực quan</td><td>trong game</td></tr><tr><td>F.E.A.R</td><td>WorldEdit (<a href="https://gamebanana.com/tools/397">FEAR SDK 1.08</a>) (<a href="https://web.archive.org/web/20170520123009/http://forums.steampowered.com/forums/showthread.php?t=1284271#post15155531">hướng dẫn</a>)</td><td>theo kịch bản</td><td>???</td><td><a href="https://discord.gg/9xYZyu4">Discord</a></td></tr><tr><td>Fortnite</td><td><a href="https://www.epicgames.com/fortnite/en-US/creative">Creative Mode</a></td><td>PvP</td><td>trực quan (<a href="https://fortnite.gamepedia.com/Devices">Devices</a>)</td><td>trong game, <a href="https://www.reddit.com/r/FortniteCreative/">Reddit</a></td></tr><tr><td>Gears of War</td><td>UnrealEd 3</td><td>theo kịch bản</td><td>trực quan</td><td>???</td></tr><tr><td>Half-Life 1</td><td><a href="https://twhl.info/wiki/page/Tools_and_Resources">Valve Hammer Editor</a> (<a href="https://twhl.info/wiki/page/Tutorial%3A_In_the_Beginning_Part_1">hướng dẫn</a>) hoặc JACK</td><td>tĩnh</td><td>trực quan (<a href="https://twhl.info/wiki/page/category%3AEntity_Guides%2BHalf-Life_Entity_Guide">entity</a>)</td><td><a href="https://twhl.info">TWHL</a></td></tr><tr><td>Halo Infinite</td><td>Forge (<a href="https://www.halowaypoint.com/news/halo-infinite-forge-fundamentals#scripting">hướng dẫn</a>)</td><td>PvP</td><td>trực quan (node)</td><td>trong game</td></tr><tr><td>Left 4 Dead 2</td><td>Hammer <a href="https://developer.valvesoftware.com/wiki/Authoring_Tools/SDK_(Left_4_Dead_2)">(L4D2 Tools)</a></td><td><a href="https://developer.valvesoftware.com/wiki/L4D2_Director_Scripts">động</a> / PvP</td><td>trực quan (<a href="https://developer.valvesoftware.com/wiki/Inputs_and_Outputs">I/O</a>) + code (<a href="https://developer.valvesoftware.com/wiki/L4D2_Vscripts">VScript</a>)</td><td><a href="https://steamcommunity.com/app/550/workshop/">Steam</a></td></tr><tr><td>Metro Exodus</td><td><a href="https://exodus-sdk.atlassian.net/wiki/spaces/ESDK/overview">Exodus SDK</a></td><td><a href="https://exodus-sdk.atlassian.net/wiki/spaces/ESDK/pages/1714597651/NPC+Combat">tĩnh</a></td><td>trực quan (<a href="https://exodus-sdk.atlassian.net/wiki/spaces/ESDK/pages/1714591047/VS+Editor">VS</a>)</td><td><a href="https://mod.io/g/exodussdk">mod.io</a></td></tr><tr><td>Minecraft</td><td>Creative Mode (<a href="https://www.reddit.com/r/Minecraft/comments/qmndk/the_gigantic_guide_for_building/">hướng dẫn</a>) / <a href="https://mcforge.readthedocs.io/en/1.15.x/gettingstarted/">Forge</a></td><td>tĩnh / động</td><td>code (Java  Eclipse+Forge)</td><td><a href="https://www.planetminecraft.com/">Planet Minecraft</a>, <a href="https://www.curseforge.com/minecraft/worlds">CurseForge</a></td></tr><tr><td><a href="https://www.prodeusgame.com/">Prodeus</a></td><td>trong game (<a href="https://steamcommunity.com/app/964800/discussions/0/2846795319618738927/">hướng dẫn</a>)</td><td>tĩnh</td><td>???</td><td><a href="https://discord.gg/GY3gCQU">Discord chính thức</a></td></tr><tr><td><a href="https://blendogames.com/qc/">Quadrilateral Cowboy</a></td><td>DarkRadiant (<a href="https://steamcommunity.com/sharedfiles/filedetails/?id=701335671">hướng dẫn</a>)</td><td>--</td><td>code (DoomScript)</td><td><a href="https://steamcommunity.com/app/240440/discussions/1">Diễn đàn Steam</a></td></tr><tr><td>Quake 2</td><td><a href="https://kristianduske.com/trenchbroom/">TrenchBroom</a> (<a href="https://www.youtube.com/watch?v=P2bFcL32lUE">video</a>)</td><td>tĩnh</td><td>trực quan (entity)</td><td><a href="https://www.map-center.com/">Map-Center</a></td></tr><tr><td>Quake 3 Arena</td><td><a href="https://github.com/Garux/netradiant-custom">NetRadiant-c</a>, <a href="https://icculus.org/gtkradiant/">GtkRadiant</a></td><td>PvP</td><td>trực quan (entity)</td><td><a href="https://lvlworld.com/">LvL World</a>, <a href="https://www.map-center.com/">Map-Center</a></td></tr><tr><td>Quake 4</td><td><a href="https://www.iddevnet.com/quake4/LevelEditor.html">Q4Radiant</a></td><td>tĩnh</td><td>code (<a href="https://www.iddevnet.com/quake4/ScriptFile.html">.script</a>)</td><td><a href="https://www.map-center.com/">Map-Center</a></td></tr><tr><td>Roblox</td><td><a href="https://www.roblox.com/create">Studio</a> (<a href="https://developer.roblox.com/en-us/learn-roblox/studio-basics">hướng dẫn</a>)</td><td>tất cả?</td><td>code (Lua)</td><td><a href="http://discord.gg/roblox">Discord chính thức</a>, <a href="https://scriptinghelpers.org/">RobloxHelpers</a></td></tr><tr><td>Shadowrun</td><td>Shadowrun Editor (<a href="https://shadowrun-series.fandom.com/wiki/Getting_Started">hướng dẫn</a>)</td><td>theo kịch bản (RPG)</td><td>code (<a href="https://shadowrun-series.fandom.com/wiki/Gumbo_Script_101">Gumbo</a>)</td><td><a href="https://steamcommunity.com/app/346940/workshop/">Steam</a></td></tr><tr><td>Skyrim</td><td><a href="https://www.creationkit.com/">Creation Kit</a></td><td>tĩnh</td><td>code (Papyrus)</td><td><a href="https://www.nexusmods.com/skyrim">NexusMods</a></td></tr><tr><td>Stalker: Call of Pripyat</td><td>X-Ray Engine SDK</td><td>động</td><td>???</td><td>???</td></tr><tr><td>Thief 1 / Thief Gold / Thief 2</td><td><a href="https://www.ttlg.com/forums/showthread.php?t=141708">DromEd</a> (<a href="https://www.ttlg.com/forums/showthread.php?t=131800">hướng dẫn</a>, <a href="https://dromed.whoopdedo.org/">wiki</a>)</td><td>tĩnh (lén lút)</td><td>trực quan (<a href="https://www.ttlg.com/forums/showthread.php?t=131800#stimulus">Stim</a>) + code (<a href="https://www.ttlg.com/forums/showthread.php?t=131800#scripts">OSM</a>)</td><td><a href="https://www.ttlg.com/forums/forumdisplay.php?f=85">TTLG</a></td></tr><tr><td>Thief 3 / "Thief: Deadly Shadows"</td><td><a href="https://www.ttlg.com/forums/showthread.php?t=94005">T3ed</a> (<a href="http://www.shadowdarkkeep.com/files/komagtutt3.htm">hướng dẫn</a>)</td><td>tĩnh (lén lút)</td><td>trực quan (Actors,  Triggerscript)</td><td><a href="https://www.ttlg.com/forums/forumdisplay.php?f=138">TTLG</a></td></tr><tr><td>Unreal Tournament (1999) ("UT99")</td><td>UnrealED 2.1 / <a href="https://www.oldunreal.com/oldunrealpatches.html">227h</a> (<a href="https://www.oldunreal.com/wiki/index.php?title=Tutorials">hướng dẫn</a>)</td><td>PvP</td><td>trực quan (Actors) + code (<a href="https://www.oldunreal.com/wiki/index.php?title=Chimeric">UScript</a>)</td><td><a href="https://www.oldunreal.com/">Oldunreal</a>, <a href="https://ut99.org">ut99.org</a></td></tr><tr><td><a href="https://www.epicgames.com/unrealtournament/">Unreal Tournament 4</a> (đã chết)</td><td>Unreal Engine 4 (<a href="https://www.epicgames.com/unrealtournament/tutorials">hướng dẫn</a>)</td><td>PvP</td><td>trực quan (<a href="https://docs.unrealengine.com/en-US/Engine/Blueprints/">Blueprint</a>)</td><td><a href="http://discord.gg/unrealtournament">Discord</a></td></tr></tbody></table>

## Trình chỉnh sửa level 2D

Nếu engine của bạn đã có sẵn trình chỉnh sửa level 2D tích hợp, khả năng cao cứ dùng nó là được. Nhưng với các engine tự viết hoặc trên nền web, bạn sẽ cần một trình chỉnh sửa level 2D độc lập, có lẽ là **Tiled** hoặc **LDtk**.

<table data-full-width="false"><thead><tr><th width="161.71575615126437">Trình chỉnh sửa level 2D</th><th>Ghi chú</th></tr></thead><tbody><tr><td><em>Tích hợp sẵn trong Godot</em></td><td><a href="https://docs.godotengine.org/en/stable/tutorials/2d/using_tilemaps.html">TileMaps</a>; hỗ trợ autotile</td></tr><tr><td><em>Tích hợp sẵn trong Unity</em></td><td><a href="https://docs.unity3d.com/Manual/class-SpriteShapeRenderer.html">Sprite Shapes</a>, <a href="https://docs.unity3d.com/Manual/class-Tilemap.html">Tilemaps</a>, <a href="https://docs.unity3d.com/Packages/com.unity.2d.tilemap.extras@latest/">Tilemap Extras</a></td></tr><tr><td><em>Tích hợp sẵn trong Unreal</em></td><td><a href="https://docs.unrealengine.com/4.27/en-US/AnimatingObjects/Paper2D/TileMaps/">Paper2D tilemaps</a>? thú thật thì chẳng mấy ai dùng Unreal để làm game 2D đâu</td></tr><tr><td><a href="https://ldtk.io/"><strong>LDtk</strong></a></td><td>trình chỉnh sửa độc lập hiện đại hơn, tinh gọn, nhiều tính năng với khả năng tương thích engine ngày càng mở rộng</td></tr><tr><td><a href="https://www.mapeditor.org/"><strong>Tiled</strong></a></td><td>trình chỉnh sửa độc lập lâu đời nhất, phổ biến với rất nhiều tính năng, nhưng dạo này ít đà phát triển hơn</td></tr><tr><td><a href="https://ogmo-editor-3.github.io/">Ogmo</a></td><td>không còn được phát triển tích cực nữa, nhưng vẫn đơn giản và chắc chắn</td></tr></tbody></table>

![ảnh chụp màn hình Tiled, một trình chỉnh sửa level 2D dạng ô (tile-based) độc lập, miễn phí và mã nguồn mở](IMG408)

## Công cụ đồ họa 3D

**Chúng tôi không khuyến khích dùng các công cụ dựng hình 3D để xây dựng level.** Nhưng rất nhiều người vẫn cứ làm thế thôi.

Nhìn chung chúng tôi gợi ý **Blender,** phần mềm mã nguồn mở miễn phí đủ sức cạnh tranh với các công cụ thương mại. Các nhà phát triển kỳ cựu thường chuộng Maya hoặc Max hơn vì họ đã quen dùng sẵn rồi. Nhưng về cơ bản Blender mới là tương lai.

<table data-full-width="false"><thead><tr><th width="165.57142857142856">Công cụ</th><th>Ghi chú</th></tr></thead><tbody><tr><td><a href="https://www.blender.org/"><strong>Blender</strong></a></td><td>miễn phí, mã nguồn mở và phổ biến; nếu phân vân thì cứ dùng cái này! cũng nên thử thêm: <a href="https://github.com/EvilReFlex/ERF_LevelBuddyBlender">LevelBuddy</a>, <a href="https://github.com/leukbaars/DreamUV">DreamUV</a></td></tr><tr><td><a href="https://www.autodesk.com/products/maya/overview">Maya</a></td><td>phổ biến trong ngành game và phim ảnh, đắt đỏ nhưng <a href="https://www.autodesk.com/education/free-software/featured">miễn phí cho sinh viên</a></td></tr><tr><td><a href="https://www.autodesk.com/products/3ds-max/overview">3DS Max</a></td><td>phổ biến trong ngành game và kiến trúc, đắt đỏ nhưng <a href="https://www.autodesk.com/education/free-software/featured">miễn phí cho sinh viên</a></td></tr><tr><td><a href="https://www.maxon.net/">Cinema 4D</a></td><td>không thường được dùng trong ngành game nhưng rất được ưa chuộng, <a href="https://www.maxon.net/en-us/training/educational-solutions/educational-solutions/students/">miễn phí cho sinh viên</a></td></tr><tr><td><a href="https://www.sketchup.com/">SketchUp</a></td><td>được các kiến trúc sư sử dụng nhưng không có công cụ <a href="http://wiki.polycount.com/wiki/Topology">topo</a> / <a href="http://wiki.polycount.com/wiki/Texture_Coordinates">UV</a>, đừng dùng phần mềm này sau bước <a href="https://book.leveldesignbook.com/process/blockout.md">blockout</a></td></tr></tbody></table>

## Công cụ đồ họa 2D

Các công cụ đồ họa 2D tốt cực kỳ quan trọng để vẽ bố cục (layout) level và sơ đồ, đồng thời thiết yếu cho việc tự tạo đồ họa và texture của riêng bạn. Một số công cụ trong đây thậm chí còn chạy trực tuyến miễn phí ngay trên trình duyệt của bạn.

<table data-full-width="false"><thead><tr><th width="165.57142857142856">Công cụ</th><th>Ghi chú</th></tr></thead><tbody><tr><td><a href="https://www.adobe.com/products/photoshop"><strong>Photoshop</strong></a></td><td>phần mềm chỉnh ảnh / vẽ tranh đắt đỏ</td></tr><tr><td><a href="https://www.adobe.com/products/illustrator"><strong>Illustrator</strong></a></td><td>đắt đỏ, rất tốt để vẽ map vector</td></tr><tr><td><a href="https://substance3d.com"><strong>Substance</strong></a></td><td>đắt đỏ, công cụ tạo texture mạnh mẽ và phổ biến</td></tr><tr><td><a href="https://affinity.serif.com/en-us/photo/"><strong>Affinity</strong></a></td><td>phần mềm miễn phí thay thế cho Photoshop / Illustrator</td></tr><tr><td><a href="https://www.photopea.com">Photopea</a></td><td>bản sao Photoshop miễn phí có quảng cáo, chạy ngay trên trình duyệt (!)</td></tr><tr><td><a href="https://krita.org/">Krita</a></td><td>phần mềm mã nguồn mở miễn phí thay thế Photoshop</td></tr><tr><td><a href="https://www.getpaint.net/">Paint.NET</a></td><td>phần mềm mã nguồn mở miễn phí thay thế Photoshop</td></tr><tr><td><a href="https://www.gimp.org/">GIMP</a></td><td>bản thay thế Photoshop kiểu cổ điển miễn phí với cái tên dở tệ</td></tr><tr><td><a href="https://www.aseprite.org/">Aesprite</a></td><td>công cụ vẽ pixel art giá rẻ và phổ biến</td></tr><tr><td><a href="https://inkscape.org/">Inkscape</a></td><td>phần mềm mã nguồn mở miễn phí thay thế Illustrator</td></tr><tr><td><a href="https://boxy-svg.com/">Boxy SVG</a></td><td>công cụ trực tuyến miễn phí thay thế Illustrator, chạy trên trình duyệt</td></tr><tr><td><a href="https://www.pureref.com/"><strong>PureRef</strong></a></td><td>công cụ làm moodboard / quản lý ảnh tham khảo miễn phí (PWYW - trả tùy tâm)</td></tr><tr><td><a href="https://allusion-app.github.io/"><strong>Allusion</strong></a></td><td>trình quản lý moodboard mã nguồn mở miễn phí có kéo-thả giống PureRef</td></tr></tbody></table>

## Công cụ lập kế hoạch

Những công cụ ghi chép và viết lách tốt có thể giúp bạn viết tài liệu thiết kế, lập kế hoạch dự án, theo dõi đầu việc và cộng tác với người khác.

<table data-full-width="false"><thead><tr><th width="180.57142857142856">Công cụ</th><th>Mô tả</th></tr></thead><tbody><tr><td><em><strong>sổ tay</strong> (ngoài đời thực)</em></td><td><em>nhiều nhà thiết kế giữ một cuốn sổ giấy cá nhân; hãy coi nó như một tab trình duyệt di động luôn bật sẵn với thời lượng pin vô cực</em></td></tr><tr><td><a href="https://obsidian.md/"><strong>Obsidian</strong></a></td><td>dịch vụ freemium để ghi chú nhóm / wiki / tài liệu</td></tr><tr><td><a href="https://www.notion.so/">Notion</a></td><td>dịch vụ freemium để ghi chú nhóm / wiki / tài liệu</td></tr><tr><td><a href="https://miro.com/">Miro</a></td><td>dịch vụ freemium cho bảng trắng cộng tác / lập kế hoạch </td></tr><tr><td><a href="https://trello.com/">Trello</a></td><td>dịch vụ freemium để lập kế hoạch dự án dạng thẻ "kanban"</td></tr></tbody></table>

## Điểm lại nhé\...

* để [học nền tảng level design 3D](#moddable-games-recommended), chúng tôi gợi ý **mod Quake hoặc Doom**
* để [làm level 2D](#2d-level-editors), chúng tôi gợi ý **Tiled**
* để [làm đồ họa 3D nói chung](#3d-art-tools), chúng tôi gợi ý **Blender**
* để [làm đồ họa 2D nói chung](#2d-art-tools), cả thế giới vẫn dùng **Photoshop**
* để [lập kế hoạch](#planning-tools), chúng tôi gợi ý giữ **một cuốn sổ tay giấy ngoài đời thực** cho phác thảo cá nhân, ghi chép, v.v.
* nhưng dù sao đi nữa, **bạn cứ dùng bất cứ thứ gì mình thấy thoải mái**, vì việc làm và hoàn thành sản phẩm quan trọng hơn sự đồng thuận của số đông
  * công cụ level design tối thượng chính là *"thực sự để tâm cho ra hồn"*

<<<PAGE appendix/tools/trenchbroom.md>>>
# TrenchBroom

thông tin và tài nguyên cho công cụ chỉnh sửa level (màn chơi) dạng brush hiện đại này

[**TrenchBroom**](L406) (hay TrenchBroom 2, hoặc TB) là một trình chỉnh sửa level 3D đa nền tảng, mã nguồn mở, miễn phí với lối dựng hình theo dạng brush kiểu Quake được hiện đại hóa cùng các bản cập nhật và hỗ trợ liên tục. Nó được sử dụng rộng rãi trong nhiều cộng đồng mod cũng như các dự án thương mại.

Chúng tôi gợi ý TB như một công cụ chỉnh sửa level 3D đa năng khá ổn, có khả năng hoạt động với nhiều engine game khác nhau trên Windows, macOS và Linux.

{% embed url="<https://www.youtube.com/watch?v=shcAvnYp9ow>" %}

## Quy trình làm việc

TB tách khỏi các trình chỉnh sửa level thời Quake trước đây để nhấn mạnh vào việc dựng hình 3D trong một khung nhìn duy nhất.

Các mặt phẳng cắt (clipping plane) có thể ở dạng 3D, và mọi brush đều được tự động kiểm tra tính lồi. TB cũng rất mạnh trong việc chỉnh kích thước nhiều brush cùng lúc, với cách xử lý các mặt phẳng dùng chung và kéo khối theo ngữ cảnh giống SketchUp.

Chỉ tính riêng khả năng dựng hình thôi, chúng tôi đã khuyên dùng TB để xây dựng [blockout (khối thô)](L4), nhưng nó cũng cho phép dựng mô hình và phủ texture chi tiết đến bất ngờ khi [hoàn thiện mỹ thuật (art pass)](L8).

{% columns %}
{% column width="50%" %}

![](IMG409)

![](IMG410)

*bộ sưu tập các bản demo dựng hình và phủ texture trên TB, từ* [*"Bal's Quake Mapping Tips & Tricks"*](L498) *của Benoit "Bal" Stordeur*
{% endcolumn %}

{% column width="50%" %}

![](IMG411)

![](IMG412)
{% endcolumn %}
{% endcolumns %}

## TrenchBroom có phù hợp với dự án không phải Quake của tôi không?

Nếu dự án của bạn không phải là mod cho Quake, có vài khía cạnh cần cân nhắc:

* **Hỗ trợ .MAP / .BSP**: engine của bạn có thể nhập hoặc biên dịch [file .MAP](L499) hoặc file .BSP không?
  * Định dạng file chính của TB là **Quake .MAP** dạng văn bản thuần, biến thể Valve ("version 220")
  * Nếu không phải engine Quake, bạn sẽ cần một plugin để nhập file .MAP hoặc .BSP đã biên dịch
  * Trường hợp tệ nhất: xuất các brush sang .OBJ nhưng mất toàn bộ dữ liệu entity
* **Tích hợp tài nguyên (asset):** TB có thể kết nối vào các tài nguyên game của bạn không?
  * TB có thể đọc **các định dạng file phổ biến** như PNG, JPG, FBX, OBJ, v.v.
  * Một số plugin có thể **đồng bộ sang các định dạng của Quake**, ví dụ các gói texture như .WAD
* **Scripting:** nhu cầu scripting của bạn phức tạp đến mức nào?
  * Để đặt các đối tượng trong game hoặc viết script, TB lấy **định nghĩa entity** từ các file [**.FGD**](L500).
  * TB ổn cho kiểu scripting đơn giản kiểu Quake: đặt đồ vật, nối nút bấm với cửa, hay vạch các lộ trình đơn giản... nhưng sẽ hơi khổ sở nếu dùng để dựng cutscene hay biên đạo các chuỗi sự kiện phức tạp.
  * Hoặc có lẽ chỉ nên dùng TB cho việc dựng hình 3D và đánh dấu bố cục, còn toàn bộ phần scripting thì làm trực tiếp trong bất kỳ engine game nào bạn đang dùng.

## Khả năng tương thích engine / quy trình (pipeline) của TrenchBroom

<table><thead><tr><th width="147.423579283495">Game / Engine</th><th width="295">Hỗ trợ .MAP</th><th>Tích hợp tài nguyên</th></tr></thead><tbody><tr><td><strong>Godot</strong> </td><td>nhập qua <a href="https://github.com/func-godot/func_godot_plugin">FuncGodot</a> (<a href="https://func-godot.github.io/func_godot_docs/FuncGodot%20Manual/FuncGodot%20Manual.html">tài liệu</a>) hoặc <a href="https://github.com/QodotPlugin/qodot-plugin"><del>Qodot</del></a> <del>(</del><a href="https://qodotplugin.github.io/"><del>tài liệu</del></a><del>)</del> <em>(đã ngừng phát triển)</em></td><td>các định dạng file phổ biến, FGD / WAD qua plugin</td></tr><tr><td><strong>Unity</strong></td><td>nhập qua <a href="https://assetstore.unity.com/packages/tools/level-design/tremble-map-importer-277805">Tremble</a>, <a href="https://github.com/chunky-cat/Qunity">Qunity</a>, <a href="https://github.com/radiatoryang/scopa">Scopa</a>, hoặc <a href="https://github.com/wfowler1/Unity3D-BSP-Importer">Unity3D-BSP-Importer</a></td><td>các định dạng file phổ biến, FGD / WAD qua một số plugin</td></tr><tr><td><strong>Unreal</strong></td><td>nhập qua <a href="https://nte.itch.io/hammuer">HammUEr</a> (<a href="https://store.steampowered.com/news/app/1371690/view/2905347823300141067">hướng dẫn</a>)</td><td>các định dạng file phổ biến, texture qua TextUEr (<a href="https://store.steampowered.com/news/app/1371690/view/2905347823300141067">hướng dẫn</a>)</td></tr><tr><td>Quake 1</td><td>biên dịch sang BSP qua <a href="https://github.com/ericwa/ericw-tools">EricW-tools</a></td><td>tích hợp sẵn FGD / WAD / MDL</td></tr><tr><td>Quake 2</td><td>biên dịch sang BSP qua <a href="https://github.com/qbism/q2tools-220">q2tools-220</a></td><td>tích hợp sẵn FGD / WAL / MD2</td></tr><tr><td>Quake 3 (<a href="https://github.com/TrenchBroom/TrenchBroom/issues/2425">chưa hoàn thiện</a>)</td><td>biên dịch sang BSP qua <a href="http://q3map2.robotrenegade.com/">q3map2</a></td><td>tích hợp sẵn MD3 / v.v. nhưng chưa hỗ trợ chỉnh sửa patch (hoặc chẳng bao giờ?)</td></tr><tr><td>Half-Life (<a href="https://github.com/TrenchBroom/TrenchBroom/issues/1140">gần xong</a>)</td><td>biên dịch sang BSP qua <a href="http://zhlt.info/">ZHLT v3.4+</a> / VHLT (<a href="https://twhl.info/wiki/page/Tutorial%3A_Setting_up_TrenchBroom_for_GoldSource_games#Setting_up_VHLT">hướng dẫn</a>)</td><td>tích hợp sẵn FGD / WAD3 / MDL</td></tr><tr><td>Doom 3 (<a href="https://github.com/RobertBeckebans/TrenchBroomBFG">bản fork</a>)</td><td>qua <a href="https://github.com/RobertBeckebans/TrenchBroomBFG">bản fork tùy chỉnh Trenchbroom-BFG</a></td><td>qua <a href="https://github.com/RobertBeckebans/TrenchBroomBFG">bản fork tùy chỉnh Trenchbroom-BFG</a></td></tr></tbody></table>

* **Nếu làm map cho Quake**, hãy hỏi trợ giúp tại [**Quake Mapping Discord**](L501)
* **Nếu dùng Godot, hãy hỏi trợ giúp tại** [**FuncGodot Discord**](L502)
* Để xây dựng trình nhập file .MAP cho bất kỳ engine nào, xem [Định dạng file MAP](L499) để biết thông tin và code mẫu
* Đối với các engine không phải Quake, bạn phải tạo một [cấu hình game cho TrenchBroom](L503). Xem [thư mục `/resources/games/` trên repo GitHub](L504) để tham khảo các file cấu hình mẫu.
* Lưu ý rằng, TB có lẽ không phải công cụ tốt nhất cho các engine Quake 3 hoặc Doom 3. Xem [Công cụ](L20) để có danh sách đầy đủ các engine game và trình chỉnh sửa level được gợi ý.

## Tài nguyên và Cộng đồng

* [Sổ tay hướng dẫn TrenchBroom](L505)
* [Tải TrenchBroom trên GitHub](L506)
* [Repo TrenchBroom trên GitHub](L507)
* [TrenchBroom Discord](L508)
* [**Loạt video hướng dẫn nhanh nhập môn TrenchBroom**](L509) của David "dumptruck\_ds" Spell giả định rằng bạn đang làm map cho Quake, nhưng quy trình thiết lập chung vẫn tương tự khi làm map cho bất kỳ engine nào.
* [**Bal's Quake Mapping Tips & Tricks (2022)**](L498) của Benoit "Bal" Stordeur là một tài liệu cực kỳ đáng đọc cho các kỹ thuật dựng hình Trenchbroom ở mức trung cấp / nâng cao. Dù Stordeur làm việc trên Quake, những lời khuyên của anh ấy vẫn áp dụng được khi dùng Trenchbroom cho bất kỳ tựa game nào.

### Các công cụ tiện ích cho TrenchBroom

* (Windows) [**OBJ2MAP**](L510) của Warren Marshall / Aleksander Marhall chuyển đổi mô hình 3D .OBJ thành các brush .MAP. Xin cảnh báo trước là công cụ này đã khá cũ, nhưng nó hữu ích cho các hình khối phức tạp, địa hình, hoặc hình học tham chiếu.
  * LƯU Ý: Nếu bạn đang dùng một engine game hiện đại, cứ nhập trực tiếp file .OBJ vào luôn, không cần dùng công cụ này. Tiện ích này chủ yếu dành cho những người làm map Quake / Half-Life.
* (web) [**TrenchBroom Prefabs**](L511) của SpaceHare cho phép bạn sao chép và dán các hình khối cơ bản như hình trụ, vòm và cầu thang thẳng vào trình chỉnh sửa.
* (web) [**func\_terrain**](L512) của Jackson Palmer cho phép bạn tạo địa hình dạng brush kiểu "súp tam giác" (triangle soup) bằng các mẫu nhiễu (noise pattern) hoặc tự vẽ bản đồ độ cao (heightmap) của riêng mình

![ảnh chụp màn hình nhiều prefab hình khối cơ bản của TrenchBroom có thể sao chép và dán, [công cụ web của SpaceHare](L497)](IMG413)

<<<PAGE appendix/resources.md>>>
# Tài sản & Tài nguyên

Nơi tìm các tài sản đồ họa miễn phí (mô hình, texture, vật liệu) để dùng trong các level (màn chơi)

Trang này liệt kê các tài sản đồ họa miễn phí (mô hình, texture, vật liệu) để dùng trong các level.

* Chúng tôi chỉ liệt kê các trang web có gói tải xuống **miễn phí** đáng tin cậy + **định dạng file thông dụng** hoạt động được trong hầu hết các engine.
* "Giấy phép CC" ám chỉ các tài sản miễn phí đi kèm giấy phép thoáng theo kiểu [Creative Commons](L513) hoặc [phạm vi công cộng (public domain)](L514). Có thể sẽ yêu cầu ghi nguồn (attribution).
* Thêm tài nguyên khác:
  * [**Sách**](L476): danh sách các cuốn sách level design khác, kèm tóm tắt ngắn gọn
  * [**Tài nguyên Quake**](L271): danh sách các file texture .WAD miễn phí và các tệp chuyên dụng khác cho Quake

## Mô hình 3D và đạo cụ (miễn phí)

<table><thead><tr><th width="167.06503116428522">Trang web</th><th width="436.9644546233042">Nội dung</th><th width="137" data-type="checkbox">Giấy phép CC?</th></tr></thead><tbody><tr><td><a href="https://sketchfab.com/"><strong>Sketchfab</strong></a></td><td>kho tài sản low poly + tả thực + quét 3D miễn phí lớn nhất trên internet; chất lượng không đồng đều; nhớ lọc theo mục "Downloadable"!</td><td>true</td></tr><tr><td><a href="https://opengameart.org/art-search-advanced?keys=&#x26;title=&#x26;field_art_tags_tid_op=or&#x26;field_art_tags_tid=&#x26;name=&#x26;field_art_type_tid%5B%5D=10&#x26;sort_by=count&#x26;sort_order=DESC&#x26;items_per_page=48&#x26;Collection="><strong>OpenGameArt</strong></a></td><td>rất nhiều mô hình miễn phí được thiết kế cho game, nhưng chất lượng chênh lệch rất lớn</td><td>true</td></tr><tr><td><a href="https://www.kenney.nl/assets?q=3d"><strong>Kenney</strong></a></td><td>người tạo tài sản miễn phí năng suất nhất trong làng game; rất nhiều bộ tileset 3D low poly được thiết kế chỉn chu</td><td>true</td></tr><tr><td><a href="http://quaternius.com/"><strong>Quaternius</strong></a></td><td>một người tạo tài sản miễn phí cực kỳ năng suất khác, rất nhiều đạo cụ và nhân vật 3D low poly miễn phí</td><td>true</td></tr><tr><td><a href="https://www.fertilesoilproductions.com/"><strong>Fertile Soil</strong></a></td><td>rất nhiều module / tileset 3D low poly chất lượng, có tích hợp đặc biệt cho Unity nhưng dùng được cho mọi engine</td><td>true</td></tr><tr><td><a href="https://www.blendswap.com/"><strong>BlendSwap</strong></a></td><td>nơi trao đổi mô hình cộng đồng miễn phí cho người dùng Blender... không khó để học cách xuất mô hình từ .blend sang .fbx / .obj đâu</td><td>true</td></tr><tr><td><a href="https://turbosquid.com"><strong>Turbosquid</strong></a></td><td>từng là nền tảng kho 3D lớn nhất trên internet; vẫn còn kha khá đồ miễn phí ổn áp ở đó</td><td>false</td></tr></tbody></table>

## Vật liệu và texture (miễn phí)

<table><thead><tr><th width="173.27635497026913">Trang web</th><th width="424.24890532629405">Nội dung</th><th data-type="checkbox">Giấy phép CC?</th></tr></thead><tbody><tr><td><a href="https://polyhaven.com/"><strong>Polyhaven</strong></a></td><td>rất nhiều vật liệu PBR 8k+ quét ảnh thực miễn phí, cũng như thư viện mô hình high poly</td><td>true</td></tr><tr><td><a href="https://ambientcg.com/"><strong>ambientCG</strong></a></td><td>trước đây là CC0Textures; rất nhiều vật liệu 4k / 8k chất lượng cao có hỗ trợ PBR</td><td>true</td></tr><tr><td><a href="https://opengameart.org/art-search-advanced?keys=&#x26;title=&#x26;field_art_tags_tid_op=or&#x26;field_art_tags_tid=&#x26;name=&#x26;field_art_type_tid%5B%5D=14&#x26;sort_by=count&#x26;sort_order=DESC&#x26;items_per_page=48&#x26;Collection="><strong>OpenGameArt</strong></a></td><td>rất nhiều texture miễn phí thiết kế cho game theo phong cách vẽ tay, chất lượng không đồng đều</td><td>true</td></tr><tr><td><a href="https://texture.ninja/"><strong>Texture Ninja</strong></a></td><td>nguồn ảnh chụp miễn phí rất hợp với chất retro</td><td>true</td></tr><tr><td><a href="https://texturelabs.org/"><strong>Texturelabs</strong></a></td><td>bộ sưu tập nguồn ảnh chụp miễn phí nhỏ hơn</td><td>true</td></tr></tbody></table>

### Texture nguyên mẫu cho blockout (khối thô)

Khi làm [blockout](L4), chúng tôi khuyên bạn nên dùng các texture giữ chỗ có kẻ lưới để tạo nguyên mẫu cho hình học của level. Việc này giúp thiết lập tỷ lệ và [kích thước chuẩn (metrics)](L25) nhất quán cho level.

* [Gridbox Prototype Materials](L515) của Ciathyza (Unity)
* [ProtoTools](L516) của Code Respawn (Unreal 4)
* [Blockout Material](L517) của Tom Looman (Unreal 4)
* [Prototype Textures](L518) của Kenney (.png)

### Skybox

Skybox là một loại texture cubemap 6 mặt đặc biệt tạo ảo giác về một phông nền bầu trời ở xa. Các engine game đương đại thường dùng shader bầu trời tạo bằng thuật toán / vòm trời (skydome), nhưng đôi khi những cách làm kiểu cũ lại hiệu quả hơn.

#### Skybox kiểu Quake / Half-Life

* <https://www.quaddicted.com/webarchive/kell.quaddicted.com/skyboxes.html>
* <https://lvlworld.com/review/Quake%203%20Arena%20skybox%20collection>
* <http://www.simonoc.com/pages/artwork.htm>

## Tileset và sprite 2D (miễn phí)

     *Để làm các level 2D, bạn thường sẽ cần một trình chỉnh sửa level dạng ô (tile-based). Xem* [*Công cụ*](L519)*.*

<table><thead><tr><th width="185.45493562231763">Trang web</th><th width="340.5277800177405">Nội dung</th><th data-type="checkbox">Giấy phép CC?</th></tr></thead><tbody><tr><td><a href="https://opengameart.org/art-search-advanced?keys=&#x26;field_art_type_tid%5B%5D=9&#x26;sort_by=count&#x26;sort_order=DESC"><strong>OpenGameArt</strong></a></td><td>hơn 10000 gói tileset và sprite miễn phí, chủ yếu theo phong cách retro / pixel art nhưng rất đa dạng, cơ bản là nơi đầu tiên nên tìm đến</td><td>true</td></tr><tr><td><a href="https://www.kenney.nl/assets?q=2d"><strong>Kenney</strong></a></td><td>các gói tileset và sprite nét mượt, dày dặn, rất đẹp nhưng cũng cực kỳ dễ bị nhận ra</td><td>true</td></tr></tbody></table>
