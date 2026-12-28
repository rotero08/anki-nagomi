"""Made by tools/make_palettes.py. Change the themes there, not here."""
NAMES = 'FG FG_SUBTLE FG_DISABLED FG_FAINT FG_LINK CANVAS CANVAS_ELEVATED CANVAS_INSET CANVAS_OVERLAY CANVAS_CODE CANVAS_GLASS BORDER BORDER_SUBTLE BORDER_STRONG BORDER_FOCUS BUTTON_BG BUTTON_GRADIENT_START BUTTON_GRADIENT_END BUTTON_HOVER_BORDER BUTTON_DISABLED BUTTON_PRIMARY_BG BUTTON_PRIMARY_GRADIENT_START BUTTON_PRIMARY_GRADIENT_END BUTTON_PRIMARY_DISABLED SCROLLBAR_BG SCROLLBAR_BG_HOVER SCROLLBAR_BG_ACTIVE SHADOW SHADOW_INSET SHADOW_SUBTLE SHADOW_FOCUS ACCENT_CARD ACCENT_NOTE ACCENT_DANGER FLAG_1 FLAG_2 FLAG_3 FLAG_4 FLAG_5 FLAG_6 FLAG_7 STATE_NEW STATE_LEARN STATE_REVIEW STATE_BURIED STATE_SUSPENDED STATE_MARKED HIGHLIGHT_BG HIGHLIGHT_FG SELECTED_BG SELECTED_FG'.split()

# design/theme: the colours for light and for dark, in the order of the names,
# then for both: what is under the pointer, text on the main button, the accent.
THEMES = {
    'sheet/Catppuccin': (
        '#4c4f69 #696c82 #8f91a2 #a5a8b6 #8839ef #eff1f5 #ffffff #ffffff #ffffff #ffffff rgba(255,255,255,0.4) #babdc9 #dce0e8 #86899b #8839ef #ffffff #f6f6f8 #f6f6f8 #babdc9 rgba(220,224,232,0.5) #8839ef #7a33d7 #7a33d7 #bc95f2 #cbcfd9 #a8acba #8c8fa1 #bfc3ce #696c82 #696c82 #8839ef #1b63f1 #207f00 #d20f39 #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #1b63f1 #d20f39 #207f00 #b86a00 #8f7400 #8748d8 rgba(136,57,239,0.32) #4c4f69 rgba(136,57,239,0.087) #4c4f69',
        '#cdd6f4 #a6adc8 #80859d #696d83 #cba6f7 #1e1e2e #29293c #191927 #29293c #191927 rgba(41,41,60,0.4) #5a5d74 #3a3b50 #8b90aa #cba6f7 #303144 #38394d #38394d #5a5d74 rgba(58,59,80,0.5) #8864b0 #7a5a9e #7a5a9e #53416f #4a4c62 #6b6e86 #868ba4 #151520 #14141e #3a3b50 #cba6f7 #89b4fa #a6e3a1 #f38ba8 #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #89b4fa #f38ba8 #a6e3a1 #f2b56b #f0d77b #b794f6 rgba(203,166,247,0.32) #cdd6f4 rgba(203,166,247,0.134) #cdd6f4',
        '#f5f5f7 #ffffff #8839ef',
        '#35364a #14141e #cba6f7',
    ),
    'sheet/Cloud': (
        '#21272f #5c646f #878d96 #a0a6ae #1f68bc #f4f7fb #fcfdff #fcfdff #fcfdff #fcfdff rgba(252,253,255,0.4) #b4b9c1 #dadee4 #7c828c #1f68bc #fcfdff #f1f2f5 #f1f2f5 #b4b9c1 rgba(218,222,228,0.5) #1f68bc #1c5ea9 #1c5ea9 #8ab0dc #c7ccd2 #a1a7af #828992 #bac0c7 #5c646f #5c646f #1f68bc #1f6cb0 #1d7d3e #a7463c #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #1f6cb0 #a7463c #1d7d3e #b86a00 #8f7400 #8748d8 rgba(31,104,188,0.32) #21272f rgba(31,104,188,0.181) #21272f',
        '#e6e8eb #9ba2ab #747a82 #5d6269 #80b7fe #111419 #1a1e24 #0e1115 #1a1e24 #0e1115 rgba(26,30,36,0.4) #494f57 #262c33 #7e848d #80b7fe #23272d #2d3137 #2d3137 #494f57 rgba(38,44,51,0.5) #4176b8 #3a6aa6 #3a6aa6 #294568 #383e45 #5b6169 #787f87 #0c0e12 #0b0d10 #262c33 #80b7fe #7fb9f5 #82c791 #f09a8f #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #7fb9f5 #f09a8f #82c791 #f2b56b #f0d77b #b794f6 rgba(128,183,254,0.32) #e6e8eb rgba(128,183,254,0.181) #e6e8eb',
        '#f0f1f4 #ffffff #1f68bc',
        '#292d33 #0b0d10 #80b7fe',
    ),
    'sheet/Matcha': (
        '#22291a #5d6755 #879080 #a1a99b #447838 #f4f9f0 #fcfefb #fcfefb #fcfefb #fcfefb rgba(252,254,251,0.4) #b4bcad #dae1d3 #7c8674 #447838 #fcfefb #f1f3f0 #f1f3f0 #b4bcad rgba(218,225,211,0.5) #447838 #3d6c32 #3d6c32 #9cb894 #c7cfc0 #a2aa9a #828c7b #bbc2b3 #5d6755 #5d6755 #447838 #1f6cb0 #1d7d3e #a7463c #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #1f6cb0 #a7463c #1d7d3e #b86a00 #8f7400 #8748d8 rgba(68,120,56,0.32) #22291a rgba(68,120,56,0.181) #22291a',
        '#e5e9e2 #9ca594 #757d6e #5d6557 #94c38a #11160c #1a2015 #0e120a #1a2015 #0e120a rgba(26,32,21,0.4) #4a5243 #272e20 #7f8777 #94c38a #23291e #2d3328 #2d3328 #4a5243 rgba(39,46,32,0.5) #537f49 #4b7242 #4b7242 #324a2a #394031 #5c6454 #798171 #0c0f08 #0b0e08 #272e20 #94c38a #7fb9f5 #82c791 #f09a8f #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #7fb9f5 #f09a8f #82c791 #f2b56b #f0d77b #b794f6 rgba(148,195,138,0.32) #e5e9e2 rgba(148,195,138,0.176) #e5e9e2',
        '#f0f2ef #ffffff #447838',
        '#292f24 #0b0e08 #94c38a',
    ),
    'sheet/Sakura': (
        '#322125 #725d61 #99878b #b1a1a4 #a83f5e #fff4f6 #fffdfd #fffdfd #fffdfd #fffdfd rgba(255,253,253,0.4) #c5b4b7 #e9d9dc #907c80 #a83f5e #fffdfd #f5f2f2 #f5f2f2 #c5b4b7 rgba(233,217,220,0.5) #a83f5e #973955 #973955 #d39aaa #d7c6ca #b3a1a5 #968286 #cbbabd #725d61 #725d61 #a83f5e #1f6cb0 #1d7d3e #a7463c #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #1f6cb0 #a7463c #1d7d3e #b86a00 #8f7400 #8748d8 rgba(168,63,94,0.32) #322125 rgba(168,63,94,0.181) #322125',
        '#eee5e7 #b09b9f #867478 #6d5c60 #f493aa #1b1013 #271a1d #170d10 #271a1d #170d10 rgba(39,26,29,0.4) #5b494d #37262a #927e82 #f493aa #302326 #3a2d30 #3a2d30 #5b494d rgba(55,38,42,0.5) #b2586f #a04f64 #a04f64 #663441 #49383c #6d5b5f #8c787c #130b0d #120a0c #37262a #f493aa #7fb9f5 #82c791 #f09a8f #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #7fb9f5 #f09a8f #82c791 #f2b56b #f0d77b #b794f6 rgba(244,147,170,0.32) #eee5e7 rgba(244,147,170,0.181) #eee5e7',
        '#f4f1f1 #ffffff #a83f5e',
        '#36292c #120a0c #f493aa',
    ),
    'sheet/Lagoon': (
        '#162a2f #51686e #7d9196 #98a9ae #02787d #eef9fc #fcfefe #fcfefe #fcfefe #fcfefe rgba(252,254,254,0.4) #abbdc1 #d1e1e5 #71868c #02787d #fcfefe #f0f3f4 #f0f3f4 #abbdc1 rgba(209,225,229,0.5) #02787d #026c70 #026c70 #78b8bc #becfd3 #97abaf #778c92 #b1c3c7 #51686e #51686e #02787d #1f6cb0 #1d7d3e #a7463c #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #1f6cb0 #a7463c #1d7d3e #b86a00 #8f7400 #8748d8 rgba(2,120,125,0.32) #162a2f rgba(2,120,125,0.181) #162a2f',
        '#e1eaec #91a6ab #6c7e83 #55666a #6dc5ca #0c181b #142327 #0a1417 #142327 #0a1417 rgba(20,35,39,0.4) #415459 #1f3136 #74898e #6dc5ca #1d2c30 #273639 #273639 #415459 rgba(31,49,54,0.5) #208086 #1d7379 #1d7379 #164c50 #304348 #52666b #6f8388 #081113 #081012 #1f3136 #6dc5ca #7fb9f5 #82c791 #f09a8f #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #7fb9f5 #f09a8f #82c791 #f2b56b #f0d77b #b794f6 rgba(109,197,202,0.32) #e1eaec rgba(109,197,202,0.176) #e1eaec',
        '#eff2f3 #ffffff #02787d',
        '#233236 #081012 #6dc5ca',
    ),
    'line/Ink': (
        '#171717 #6b6b6b #949494 #aeaeae #171717 #ffffff #ffffff #ffffff #ffffff #ffffff rgba(255,255,255,0.4) #c0c0c0 #e4e4e4 #898989 #171717 #ffffff #f3f3f3 #f3f3f3 #c0c0c0 rgba(228,228,228,0.5) #171717 #151515 #151515 #8b8b8b #d2d2d2 #aeaeae #8f8f8f #c6c6c6 #6b6b6b #6b6b6b #171717 #1f5fd0 #1c7c3c #c0392b #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #1f5fd0 #c0392b #1c7c3c #b86a00 #8f7400 #8748d8 rgba(23,23,23,0.32) #171717 rgba(23,23,23,0.181) #171717',
        '#ededed #9c9c9c #757575 #5e5e5e #ededed #121212 #1b1b1b #0f0f0f #1b1b1b #0f0f0f rgba(27,27,27,0.4) #4e4e4e #2c2c2c #808080 #ededed #242424 #2e2e2e #2e2e2e #4e4e4e rgba(44,44,44,0.5) #757575 #696969 #696969 #444444 #3d3d3d #5e5e5e #7a7a7a #0d0d0d #0c0c0c #2c2c2c #ededed #8ab4f8 #81c995 #f28b82 #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #8ab4f8 #f28b82 #81c995 #f2b56b #f0d77b #b794f6 rgba(237,237,237,0.32) #ededed rgba(237,237,237,0.134) #ededed',
        '#f2f2f2 #ffffff #171717',
        '#2b2b2b #0c0c0c #ededed',
    ),
    'line/Nord': (
        '#2e3440 #5b667a #848c9c #9ca4b1 #4c6e98 #eceff4 #f8f9fb #f8f9fb #f8f9fb #f8f9fb rgba(248,249,251,0.4) #b2bac8 #d8dee9 #7a8496 #4c6e98 #f8f9fb #eeeff2 #eeeff2 #b2bac8 rgba(216,222,233,0.5) #4c6e98 #446389 #446389 #9caec6 #c5ccd8 #a0a8b7 #808a9b #b9c0cd #5b667a #5b667a #4c6e98 #4c6e98 #53753b #ab4f59 #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #4c6e98 #ab4f59 #53753b #b86a00 #8f7400 #8748d8 rgba(76,110,152,0.32) #2e3440 rgba(76,110,152,0.181) #2e3440',
        '#eceff4 #aeb8ca #8a93a3 #747d8c #91cada #2e3440 #3b4252 #272c36 #3b4252 #272c36 rgba(59,66,82,0.4) #636c7e #434c5e #939daf #91cada #434a59 #4b5261 #4b5261 #636c7e rgba(67,76,94,0.5) #457c8b #3e707d #3e707d #395866 #535c6e #737d8f #8e98aa #20242d #1e222a #434c5e #91cada #a3c4e5 #aec997 #fdabb2 #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #a3c4e5 #fdabb2 #aec997 #f2b56b #f0d77b #b794f6 rgba(145,202,218,0.32) #eceff4 rgba(145,202,218,0.129) #eceff4',
        '#edeef1 #ffffff #4c6e98',
        '#484f5e #1e222a #91cada',
    ),
    'line/Clay': (
        '#2f241d #6e6057 #958a82 #ada39d #a54a28 #fbf5f2 #fffdfc #fffdfc #fffdfc #fffdfc rgba(255,253,252,0.4) #c1b7b1 #e5dcd7 #8c7f77 #a54a28 #fffdfc #f5f2f1 #f5f2f1 #c1b7b1 rgba(229,220,215,0.5) #a54a28 #944324 #944324 #d0a08d #d3c9c4 #afa49d #92857d #c7bdb7 #6e6057 #6e6057 #a54a28 #1f6cb0 #1d7d3e #a7463c #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #1f6cb0 #a7463c #1d7d3e #b86a00 #8f7400 #8748d8 rgba(165,74,40,0.32) #2f241d rgba(165,74,40,0.181) #2f241d',
        '#ebe7e4 #ab9f97 #827871 #696059 #f19c7e #19120e #241c17 #150f0c #241c17 #150f0c rgba(36,28,23,0.4) #574c46 #332923 #8d827a #f19c7e #2d2520 #372f2a #372f2a #574c46 rgba(51,41,35,0.5) #ae5f43 #9d563c #9d563c #643828 #453b34 #695e57 #877c74 #120d0a #100c09 #332923 #f19c7e #7fb9f5 #82c791 #f09a8f #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #7fb9f5 #f09a8f #82c791 #f2b56b #f0d77b #b794f6 rgba(241,156,126,0.32) #ebe7e4 rgba(241,156,126,0.181) #ebe7e4',
        '#f4f1f0 #ffffff #a54a28',
        '#332b26 #100c09 #f19c7e',
    ),
    'line/Moss': (
        '#26281a #626554 #8b8e80 #a5a79a #5c732d #f6f8f0 #fdfefb #fdfefb #fdfefb #fdfefb rgba(253,254,251,0.4) #b8baae #dddfd4 #818474 #5c732d #fdfefb #f2f3f0 #f2f3f0 #b8baae rgba(221,223,212,0.5) #5c732d #536829 #536829 #a9b58e #cbcdc1 #a6a89a #878a7a #bec0b4 #626554 #626554 #5c732d #1f6cb0 #1d7d3e #a7463c #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #1f6cb0 #a7463c #1d7d3e #b86a00 #8f7400 #8748d8 rgba(92,115,45,0.32) #26281a rgba(92,115,45,0.181) #26281a',
        '#e7e8e3 #a1a394 #797b6e #616357 #a8be82 #13150c #1e1f15 #10120a #1e1f15 #10120a rgba(30,31,21,0.4) #4e5043 #2b2d20 #848577 #a8be82 #27281e #313228 #313228 #4e5043 rgba(43,45,32,0.5) #687c42 #5e703b #5e703b #3e4827 #3d3f31 #606254 #7e8071 #0d0f08 #0c0e08 #2b2d20 #a8be82 #7fb9f5 #82c791 #f09a8f #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #7fb9f5 #f09a8f #82c791 #f2b56b #f0d77b #b794f6 rgba(168,190,130,0.32) #e7e8e3 rgba(168,190,130,0.181) #e7e8e3',
        '#f1f2ef #ffffff #5c732d',
        '#2d2e24 #0c0e08 #a8be82',
    ),
    'line/Plum': (
        '#2b232d #6a5f6c #928994 #aba2ac #954886 #faf5fb #fefdff #fefdff #fefdff #fefdff rgba(254,253,255,0.4) #beb6c0 #e2dbe4 #887e8a #954886 #fefdff #f3f2f4 #f3f2f4 #beb6c0 rgba(226,219,228,0.5) #954886 #864179 #864179 #c89ec0 #d0c8d2 #aca3ae #8e8490 #c4bcc6 #6a5f6c #6a5f6c #954886 #1f6cb0 #1d7d3e #a7463c #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #1f6cb0 #a7463c #1d7d3e #b86a00 #8f7400 #8748d8 rgba(149,72,134,0.32) #2b232d rgba(149,72,134,0.181) #2b232d',
        '#eae6eb #a79eaa #7f7781 #665f68 #e099d0 #171218 #221b23 #130f14 #221b23 #130f14 rgba(34,27,35,0.4) #544b56 #302832 #89808c #e099d0 #2b242c #352e36 #352e36 #544b56 rgba(48,40,50,0.5) #a05e92 #905583 #905583 #5c3855 #423a44 #665d68 #837b86 #100d11 #0f0c10 #302832 #e099d0 #7fb9f5 #82c791 #f09a8f #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #7fb9f5 #f09a8f #82c791 #f2b56b #f0d77b #b794f6 rgba(224,153,208,0.32) #eae6eb rgba(224,153,208,0.181) #eae6eb',
        '#f2f1f3 #ffffff #954886',
        '#312a32 #0f0c10 #e099d0',
    ),
    'dense/Graphite': (
        '#23272d #5e646c #888d93 #a2a6ab #2769b7 #f5f7f9 #fdfdfe #fdfdfe #fdfdfe #fdfdfe rgba(253,253,254,0.4) #b6b9be #dcdee1 #7e8289 #2769b7 #fdfdfe #f2f2f4 #f2f2f4 #b6b9be rgba(220,222,225,0.5) #2769b7 #235ea5 #235ea5 #8eb0d8 #c9cccf #a3a7ac #84898f #bcc0c4 #5e646c #5e646c #2769b7 #1f6cb0 #1d7d3e #a7463c #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #1f6cb0 #a7463c #1d7d3e #b86a00 #8f7400 #8748d8 rgba(39,105,183,0.32) #23272d rgba(39,105,183,0.181) #23272d',
        '#e7e8e9 #9ea2a8 #777b80 #606368 #7fb7ff #141619 #1e2125 #111215 #1e2125 #111215 rgba(30,33,37,0.4) #4e5156 #2b2e33 #81858b #7fb7ff #272a2e #313437 #313437 #4e5156 rgba(43,46,51,0.5) #4076b9 #3a6aa6 #3a6aa6 #2a4669 #3c3f45 #5f6268 #7c7f85 #0e0f12 #0d0e10 #2b2e33 #7fb7ff #7fb9f5 #82c791 #f09a8f #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #7fb9f5 #f09a8f #82c791 #f2b56b #f0d77b #b794f6 rgba(127,183,255,0.32) #e7e8e9 rgba(127,183,255,0.181) #e7e8e9',
        '#f1f1f3 #ffffff #2769b7',
        '#2d3034 #0d0e10 #7fb7ff',
    ),
    'dense/Tokyo Night': (
        '#343b58 #5a607c #81869c #999daf #2959aa #e6e7ed #f3f4f8 #f3f4f8 #f3f4f8 #f3f4f8 rgba(243,244,248,0.4) #adb0c2 #d0d3e0 #787d95 #2959aa #f3f4f8 #e9ebf0 #e9ebf0 #adb0c2 rgba(208,211,224,0.5) #2959aa #255099 #255099 #88a0cc #bec2d1 #9b9fb3 #7d829a #b2b6c7 #5a607c #5a607c #2959aa #2959aa #33635c #b4324c #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #2959aa #b4324c #33635c #b86a00 #8f7400 #8748d8 rgba(41,89,170,0.32) #343b58 rgba(41,89,170,0.147) #343b58',
        '#c0caf5 #9aa5ce #767e9f #606782 #7aa2f7 #1a1b26 #24283b #161720 #24283b #161720 rgba(36,40,59,0.4) #535a79 #343a55 #808ab0 #7aa2f7 #2b2f43 #32374c #32374c #535a79 rgba(52,58,85,0.5) #4d72c3 #4567b0 #4567b0 #344674 #434a67 #626a8b #7b85aa #12131b #111219 #343a55 #7aa2f7 #7dcfff #9ece6a #f7768e #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #7dcfff #f7768e #9ece6a #f2b56b #f0d77b #b794f6 rgba(122,162,247,0.32) #c0caf5 rgba(122,162,247,0.138) #c0caf5',
        '#e8eaef #ffffff #2959aa',
        '#303449 #111219 #7aa2f7',
    ),
    'dense/Gruvbox': (
        '#3c3836 #665c54 #908674 #a99f88 #af3a03 #fbf1c7 #fdf6d9 #fdf6d9 #fdf6d9 #fdf6d9 rgba(253,246,217,0.4) #c0b392 #e6d8ad #867b6a #af3a03 #fdf6d9 #f3ecd1 #f3ecd1 #c0b392 rgba(230,216,173,0.5) #af3a03 #9e3403 #9e3403 #d59665 #d3c5a0 #aca085 #8c816f #c6b997 #665c54 #665c54 #af3a03 #076678 #726d03 #9d0006 #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #076678 #9d0006 #726d03 #b86a00 #8f7400 #8748d8 rgba(175,58,3,0.32) #3c3836 rgba(175,58,3,0.161) #3c3836',
        '#ebdbb2 #bdae93 #938875 #7a7263 #fe8935 #282828 #32302f #222222 #32302f #222222 rgba(50,48,47,0.4) #696157 #45403d #9f927d #fe8935 #3a3835 #43403b #43403b #696157 rgba(69,64,61,0.5) #ba5a03 #a75103 #a75103 #714115 #57504a #7b7264 #998d79 #1c1c1c #1a1a1a #45403d #fe8935 #8eb0a3 #b8bb26 #ff8572 #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #8eb0a3 #ff8572 #b8bb26 #f2b56b #f0d77b #b794f6 rgba(254,137,53,0.32) #ebdbb2 rgba(254,137,53,0.147) #ebdbb2',
        '#f2ecd0 #ffffff #af3a03',
        '#403d39 #1a1a1a #fe8935',
    ),
    'dense/Solarized': (
        '#435359 #5e747c #8b9899 #a6aeaa #0372b4 #fdf6e3 #fffbf0 #fffbf0 #fffbf0 #fffbf0 rgba(255,251,240,0.4) #bfc0b4 #e8e1cc #808f90 #0372b4 #fffbf0 #f6f3e8 #f6f3e8 #bfc0b4 rgba(232,225,204,0.5) #0372b4 #0367a2 #0367a2 #80b4cc #d3d1c0 #aab0a8 #879594 #c6c6b8 #5e747c #5e747c #0372b4 #0372b4 #687502 #d32727 #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #0372b4 #d32727 #687502 #b86a00 #8f7400 #8748d8 rgba(3,114,180,0.32) #435359 rgba(3,114,180,0.087) #435359',
        '#c5d1d1 #93a1a1 #6a8083 #516c71 #45b6ac #002b36 #073642 #00242d #073642 #00242d rgba(7,54,66,0.4) #3c6168 #17454f #748a8c #45b6ac #103d48 #19444f #19444f #3c6168 rgba(23,69,79,0.5) #00837b #00766f #00766f #005758 #2a535b #4f6e74 #6e8588 #001e26 #001c23 #17454f #45b6ac #54ade9 #9fb000 #fe807b #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #54ade9 #fe807b #9fb000 #f2b56b #f0d77b #b794f6 rgba(69,182,172,0.32) #c5d1d1 rgba(69,182,172,0.121) #c5d1d1',
        '#f5f2e8 #ffffff #0372b4',
        '#15414d #001c23 #45b6ac',
    ),
    'dense/Phosphor': (
        '#202922 #5c675d #879088 #a0a8a1 #0a7e3a #f4f8f5 #fcfefd #fcfefd #fcfefd #fcfefd rgba(252,254,253,0.4) #b4bcb5 #dae0db #7c857c #0a7e3a #fcfefd #f1f3f2 #f1f3f2 #b4bcb5 rgba(218,224,219,0.5) #0a7e3a #097134 #097134 #7fbb98 #c7cec8 #a1aaa2 #828b83 #bac2bb #5c675d #5c675d #0a7e3a #1f6cb0 #1d7d3e #a7463c #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #1f6cb0 #a7463c #1d7d3e #b86a00 #8f7400 #8748d8 rgba(10,126,58,0.32) #202922 rgba(10,126,58,0.181) #202922',
        '#e6e9e6 #9ba49c #737b74 #5b625c #7aca8b #0c110d #151b16 #0a0e0b #151b16 #0a0e0b rgba(21,27,22,0.4) #464e47 #212923 #7c857e #7aca8b #1e241f #282e29 #282e29 #464e47 rgba(33,41,35,0.5) #328349 #2d7642 #2d7642 #1f4a2b #333b35 #586059 #767f78 #080c09 #080b08 #212923 #7aca8b #7fb9f5 #82c791 #f09a8f #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #7fb9f5 #f09a8f #82c791 #f2b56b #f0d77b #b794f6 rgba(122,202,139,0.32) #e6e9e6 rgba(122,202,139,0.181) #e6e9e6',
        '#f0f2f1 #ffffff #0a7e3a',
        '#252a26 #080b08 #7aca8b',
    ),
    'paper/Sumi': (
        '#22201d #6a655c #918d85 #a9a69f #b5342a #f7f5f0 #fdfcf9 #fdfcf9 #fdfcf9 #fdfcf9 rgba(253,252,249,0.4) #bab5aa #dcd7cb #868278 #b5342a #fdfcf9 #f2f1ee #f2f1ee #bab5aa rgba(220,215,203,0.5) #b5342a #a32f26 #a32f26 #d6948d #cbc6ba #a9a499 #8c877d #c0baaf #6a655c #6a655c #b5342a #2a5a8c #4b6b2f #b5342a #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #2a5a8c #b5342a #4b6b2f #b86a00 #8f7400 #8748d8 rgba(181,52,42,0.32) #22201d rgba(181,52,42,0.181) #22201d',
        '#ece7dc #a8a196 #817b73 #69645d #eb7a6d #1b1a18 #262422 #171614 #262422 #171614 rgba(38,36,34,0.4) #5b5751 #3a3733 #8c867d #eb7a6d #2f2d2a #383633 #383633 #5b5751 rgba(58,55,51,0.5) #be5247 #ab4a40 #ab4a40 #6c3630 #4a4742 #6c6760 #878178 #131211 #121110 #3a3733 #eb7a6d #8fb4d9 #a9c285 #eb7a6d #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #8fb4d9 #eb7a6d #a9c285 #f2b56b #f0d77b #b794f6 rgba(235,122,109,0.32) #ece7dc rgba(235,122,109,0.181) #ece7dc',
        '#f1f0ed #ffffff #b5342a',
        '#353330 #121110 #eb7a6d',
    ),
    'paper/Indigo': (
        '#1c2a3e #586679 #838e9c #9ea6b2 #1f4e8c #f3f5f7 #fcfdfe #fcfdfe #fcfdfe #fcfdfe rgba(252,253,254,0.4) #aeb7c3 #d3dae3 #778393 #1f4e8c #fcfdfe #f1f2f4 #f1f2f4 #aeb7c3 rgba(211,218,227,0.5) #1f4e8c #1c467e #1c467e #89a2c2 #c1c9d3 #9ca6b3 #7d8999 #b4bdc8 #586679 #586679 #1f4e8c #1f4e8c #3b6d4c #a83a3a #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #1f4e8c #a83a3a #3b6d4c #b86a00 #8f7400 #8748d8 rgba(31,78,140,0.32) #1c2a3e rgba(31,78,140,0.181) #1c2a3e',
        '#e3e8ef #9caabd #768293 #5f6a7a #8db3e6 #141b27 #1d2634 #111721 #1d2634 #111721 rgba(29,38,52,0.4) #4f5c6e #2e3a4c #808ea1 #8db3e6 #262f3c #2f3845 #2f3845 #4f5c6e rgba(46,58,76,0.5) #5377a7 #4b6b96 #4b6b96 #344967 #3f4b5d #606c7f #7b889b #0e131b #0d1219 #2e3a4c #8db3e6 #8db3e6 #93c4a3 #e58f8f #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #8db3e6 #e58f8f #93c4a3 #f2b56b #f0d77b #b794f6 rgba(141,179,230,0.32) #e3e8ef rgba(141,179,230,0.176) #e3e8ef',
        '#f0f1f3 #ffffff #1f4e8c',
        '#2c3542 #0d1219 #8db3e6',
    ),
    'paper/Manuscript': (
        '#2b2320 #75655d #9c9088 #b3a9a3 #a5502c #fffdf8 #ffffff #ffffff #ffffff #ffffff rgba(255,255,255,0.4) #c8b3a6 #ecd5c6 #938177 #a5502c #ffffff #f4f4f4 #f4f4f4 #c8b3a6 rgba(236,213,198,0.5) #a5502c #944828 #944828 #d2a692 #dac4b6 #b6a397 #99877c #ceb9ac #75655d #75655d #a5502c #35618a #55702f #a5502c #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #35618a #a5502c #55702f #b86a00 #8f7400 #8748d8 rgba(165,80,44,0.32) #2b2320 rgba(165,80,44,0.181) #2b2320',
        '#f0e6df #b3a297 #8a7c73 #71655e #e59a75 #211b18 #2c2521 #1c1714 #2c2521 #1c1714 rgba(44,37,33,0.4) #6a5950 #4a3a31 #99887e #e59a75 #352e2a #3e3733 #3e3733 #6a5950 rgba(74,58,49,0.5) #a96340 #98593a #98593a #653f2c #5a4a40 #79695f #938378 #171311 #151210 #4a3a31 #e59a75 #9dbddb #b0c48b #e59a75 #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #9dbddb #e59a75 #b0c48b #f2b56b #f0d77b #b794f6 rgba(229,154,117,0.32) #f0e6df rgba(229,154,117,0.181) #f0e6df',
        '#f3f3f3 #ffffff #a5502c',
        '#3b332f #151210 #e59a75',
    ),
    'paper/Celadon': (
        '#182b24 #536961 #7e918a #99a9a3 #247966 #eef8f4 #f9fdfb #f9fdfb #f9fdfb #f9fdfb rgba(249,253,251,0.4) #abbcb6 #d1e0da #72877f #247966 #f9fdfb #eef3f0 #eef3f0 #abbcb6 rgba(209,224,218,0.5) #247966 #206d5c #206d5c #89b8ad #becec8 #98aaa4 #798d85 #b2c2bc #536961 #536961 #247966 #1f6cb0 #1d7d3e #a7463c #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #1f6cb0 #a7463c #1d7d3e #b86a00 #8f7400 #8748d8 rgba(36,121,102,0.32) #182b24 rgba(36,121,102,0.181) #182b24',
        '#e2eae7 #93a79f #6d7f78 #566660 #82c4b2 #0b1712 #13221c #09130f #13221c #09130f rgba(19,34,28,0.4) #41544c #1e3029 #768982 #82c4b2 #1c2b25 #26352f #26352f #41544c rgba(30,48,41,0.5) #3e8070 #387365 #387365 #244c41 #30423b #53665e #70837c #08100d #070f0c #1e3029 #82c4b2 #7fb9f5 #82c791 #f09a8f #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #7fb9f5 #f09a8f #82c791 #f2b56b #f0d77b #b794f6 rgba(130,196,178,0.32) #e2eae7 rgba(130,196,178,0.176) #e2eae7',
        '#edf1ef #ffffff #247966',
        '#23312b #070f0c #82c4b2',
    ),
    'paper/Dusk': (
        '#262433 #636173 #8b8a99 #a4a2b0 #635dab #f3f2fb #fafafd #fafafd #fafafd #fafafd rgba(250,250,253,0.4) #b6b5c4 #dad9e6 #817f90 #635dab #fafafd #efeff3 #efeff3 #b6b5c4 rgba(218,217,230,0.5) #635dab #59549a #59549a #aba7d3 #c8c7d5 #a4a3b2 #878596 #bcbbc9 #636173 #636173 #635dab #1f6cb0 #1b7b3d #a7463c #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #1f6cb0 #a7463c #1b7b3d #b86a00 #8f7400 #8748d8 rgba(99,93,171,0.32) #262433 rgba(99,93,171,0.181) #262433',
        '#e7e7ee #a19fb1 #7b7988 #636270 #adabf3 #181720 #22212d #14131b #22212d #14131b rgba(34,33,45,0.4) #525060 #302e3d #858394 #adabf3 #2b2a36 #34333f #34333f #525060 rgba(48,46,61,0.5) #706caf #65619e #65619e #444268 #413f4e #636171 #7f7d8e #111016 #100f15 #302e3d #adabf3 #7fb9f5 #82c791 #f09a8f #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #7fb9f5 #f09a8f #82c791 #f2b56b #f0d77b #b794f6 rgba(173,171,243,0.32) #e7e7ee rgba(173,171,243,0.181) #e7e7ee',
        '#eeeef2 #ffffff #635dab',
        '#31303b #100f15 #adabf3',
    ),
    'tiles/Rosé Pine': (
        '#464261 #6e6a86 #9591a3 #ada8b4 #7a6492 #faf4ed #fffaf3 #fffaf3 #fffaf3 #fffaf3 rgba(255,250,243,0.4) #c5bcbf #ebdfd8 #8d879b #7a6492 #fffaf3 #f6f1ec #f6f1ec #c5bcbf rgba(235,223,216,0.5) #7a6492 #6e5a83 #6e5a83 #baacc0 #d8cdcc #b3aab3 #938d9f #ccc2c3 #6e6a86 #6e6a86 #7a6492 #286983 #9f5f04 #a4546b #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #286983 #a4546b #9f5f04 #b86a00 #8f7400 #8748d8 rgba(122,100,146,0.32) #464261 rgba(122,100,146,0.143) #464261',
        '#e0def4 #a8a3c4 #807c97 #68647c #c4a7e7 #191724 #26233a #15131e #26233a #15131e rgba(38,35,58,0.4) #58536d #353148 #8b86a5 #c4a7e7 #2e2b42 #37344b #37344b #58536d rgba(53,49,72,0.5) #8569a4 #785e94 #785e94 #4f4064 #46425b #696480 #85819f #121019 #100f17 #353148 #c4a7e7 #9ccfd8 #f6c177 #f07497 #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #9ccfd8 #f07497 #f6c177 #f2b56b #f0d77b #b794f6 rgba(196,167,231,0.32) #e0def4 rgba(196,167,231,0.161) #e0def4',
        '#f5f0eb #ffffff #7a6492',
        '#343148 #100f17 #c4a7e7',
    ),
    'tiles/Everforest': (
        '#465259 #657377 #909895 #a9aea8 #667500 #fdf6e3 #fffbef #fffbef #fffbef #fffbef rgba(255,251,239,0.4) #c1c1b3 #e8e2cc #868f8c #667500 #fffbef #f6f3e8 #f6f3e8 #c1c1b3 rgba(232,226,204,0.5) #667500 #5c6900 #5c6900 #b2b572 #d4d1bf #adb0a6 #8c9490 #c7c6b7 #657377 #657377 #667500 #0e75a5 #647601 #cb3534 #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #0e75a5 #cb3534 #647601 #b86a00 #8f7400 #8748d8 rgba(102,117,0,0.32) #465259 rgba(102,117,0,0.091) #465259',
        '#ede0c3 #a5ada0 #838b84 #6f7773 #a7c080 #2d353b #343f44 #262d32 #343f44 #262d32 rgba(52,63,68,0.4) #636d6e #475258 #8e968e #a7c080 #3c464a #454e50 #454e50 #636d6e rgba(71,82,88,0.5) #657c3f #5b7039 #5b7039 #49583d #556063 #717b78 #89928a #202529 #1d2226 #475258 #a7c080 #85c1b9 #a7c080 #ff999a #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #85c1b9 #ff999a #a7c080 #f2b56b #f0d77b #b794f6 rgba(167,192,128,0.32) #ede0c3 rgba(167,192,128,0.112) #ede0c3',
        '#f5f2e7 #ffffff #667500',
        '#40494c #1d2226 #a7c080',
    ),
    'tiles/Dracula': (
        '#282a36 #5b6078 #868a9d #a1a3b3 #7c4fd0 #f6f6fb #ffffff #ffffff #ffffff #ffffff rgba(255,255,255,0.4) #b7b9c8 #dedfeb #7c8095 #7c4fd0 #ffffff #f4f4f5 #f4f4f5 #b7b9c8 rgba(222,223,235,0.5) #7c4fd0 #7047bb #7047bb #b9a2e5 #caccda #a3a6b7 #82869b #bdbfce #5b6078 #5b6078 #7c4fd0 #0c779b #0a8133 #c73859 #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #0c779b #c73859 #0a8133 #b86a00 #8f7400 #8748d8 rgba(124,79,208,0.32) #282a36 rgba(124,79,208,0.181) #282a36',
        '#f8f8f2 #aeb3cc #888da2 #727588 #c7a1ff #282a36 #343746 #22232d #343746 #22232d rgba(52,55,70,0.4) #64677c #44475a #9398b0 #c7a1ff #3d404e #464956 #464956 #64677c rgba(68,71,90,0.5) #8862ba #7a58a7 #7a58a7 #584678 #54576b #74788d #8e93aa #1c1d26 #1a1b23 #44475a #c7a1ff #8be9fd #50fa7b #ff9894 #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #8be9fd #ff9894 #50fa7b #f2b56b #f0d77b #b794f6 rgba(199,161,255,0.32) #f8f8f2 rgba(199,161,255,0.181) #f8f8f2',
        '#f3f3f4 #ffffff #7c4fd0',
        '#434553 #1a1b23 #c7a1ff',
    ),
    'tiles/Ramune': (
        '#172a30 #51676f #7d9096 #98a9ae #01729f #eef9fc #fcfefe #fcfefe #fcfefe #fcfefe rgba(252,254,254,0.4) #abbcc2 #d2e1e6 #71868d #01729f #fcfefe #f1f3f4 #f1f3f4 #abbcc2 rgba(210,225,230,0.5) #01729f #01678f #01678f #78b5ce #bfcfd4 #98aab0 #788c93 #b2c2c8 #51676f #51676f #01729f #01729f #057c59 #a54358 #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #01729f #a54358 #057c59 #b86a00 #8f7400 #8748d8 rgba(1,114,159,0.32) #172a30 rgba(1,114,159,0.181) #172a30',
        '#e1e9ec #91a6ac #6b7e83 #54656a #67bff1 #0a161a #122125 #081216 #122125 #081216 rgba(18,33,37,0.4) #405258 #1d2e34 #74888e #67bff1 #1b2a2e #253438 #253438 #405258 rgba(29,46,52,0.5) #197caa #167099 #167099 #124962 #2e4046 #51646a #6e8288 #070f12 #060e11 #1d2e34 #67bff1 #6cbfee #6ecaa4 #ee98a5 #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #6cbfee #ee98a5 #6ecaa4 #f2b56b #f0d77b #b794f6 rgba(103,191,241,0.32) #e1e9ec rgba(103,191,241,0.181) #e1e9ec',
        '#eff2f3 #ffffff #01729f',
        '#223034 #060e11 #67bff1',
    ),
    'tiles/Yuzu': (
        '#2c2613 #69634c #928c79 #aaa694 #8d5e00 #faf7eb #fefdf9 #fefdf9 #fefdf9 #fefdf9 rgba(254,253,249,0.4) #beb9a6 #e3decd #88826c #8d5e00 #fefdf9 #f4f2ee #f4f2ee #beb9a6 rgba(227,222,205,0.5) #8d5e00 #7f5500 #7f5500 #c3ab76 #d1ccba #aca793 #8e8873 #c4bfad #69634c #69634c #8d5e00 #036eae #467922 #a64736 #dc3838 #d97706 #2b9348 #2f6fde #c93fb0 #128c82 #8748d8 #036eae #a64736 #467922 #b86a00 #8f7400 #8748d8 rgba(141,94,0,0.32) #2c2613 rgba(141,94,0,0.181) #2c2613',
        '#eae8df #a7a28c #7f7a67 #666250 #daab67 #171407 #221e0e #131106 #221e0e #131106 rgba(34,30,14,0.4) #544f3b #302b18 #89846f #daab67 #2b2717 #353121 #353121 #544f3b rgba(48,43,24,0.5) #986c25 #896121 #896121 #584016 #423d29 #66614c #837e69 #100e05 #0f0d05 #302b18 #daab67 #79bbf3 #97c37f #ef9b8a #ff7b72 #ffa94d #69c779 #6ea8fe #ee8bdc #4fc9bd #b794f6 #79bbf3 #ef9b8a #97c37f #f2b56b #f0d77b #b794f6 rgba(218,171,103,0.32) #eae8df rgba(218,171,103,0.181) #eae8df',
        '#f2f1ec #ffffff #8d5e00',
        '#312d1e #0f0d05 #daab67',
    ),
}
