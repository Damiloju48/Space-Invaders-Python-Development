
# Space Invaders - Testing Results

## Project
COM4008 - Space Invaders

## Test Environment
- Python 3.12
- Pygame 2.6.1
- Visual Studio Code

---

## Revision 1 - Initial Green Circle Prototype

| Test ID | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC001 | Launch Pygame window | Window opens | Window opened successfully | PASS |
| TC002 | Display background | Black background appears | Black background displayed | PASS |
| TC003 | Display player placeholder | Green circle appears centrally | Green circle displayed centrally | PASS |
| TC004 | Close game window | Game closes correctly | Window closed successfully | PASS |

### Testing Summary
The initial Pygame prototype successfully launched and displayed a black 500 x 500 window with a green circular player placeholder.

All four initial test cases passed successfully.

---

## Revision 2 - Updated Visual Prototype

| Test ID | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC005 | Launch updated game | Game window opens | Game window opened successfully | PASS |
| TC006 | Display background | Dark navy background appears | Dark navy background displayed | PASS |
| TC007 | Display player placeholder | Smaller green circle appears near bottom centre | Smaller green circle displayed correctly | PASS |
| TC008 | Close game window | Game closes correctly | Game window closed successfully | PASS |

### Testing Summary
The second revision updated the background colour, reduced the size of the player placeholder and moved it towards the bottom of the screen.

The updated prototype launched and displayed correctly.

---

## Revision 3 - Player Cannon

| Test ID | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC009 | Launch game with player cannon | Game window opens | Game window opened successfully | PASS |
| TC010 | Display player cannon | Green cannon appears near bottom centre | Green cannon displayed correctly | PASS |
| TC011 | Close game window | Game closes correctly | Game closed successfully | PASS |

### Testing Summary
The third revision replaced the circular player placeholder with a green pixel-style cannon using Pygame rectangle drawing commands.

The cannon appeared correctly near the bottom centre of the game window.

## Revision 4 - Player Movement

| Test ID | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC012 | Launch game | Game window opens | Game window opened successfully | PASS |
| TC013 | Move left | Cannon moves left | Cannon moved left successfully | PASS |
| TC014 | Move right | Cannon moves right | Cannon moved right successfully | PASS |
| TC015 | Left screen boundary | Cannon stays inside screen | Cannon stayed inside screen | PASS |
| TC016 | Right screen boundary | Cannon stays inside screen | Cannon stayed inside screen | PASS |


## Revision 5 - Player Shooting

| Test ID | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC017 | Press Space | A bullet fires | Bullet fired successfully | PASS |
| TC018 | Bullet movement | Bullet travels upwards | Bullet travelled upwards | PASS |
| TC019 | Multiple bullets | Multiple bullets can appear on screen | Multiple bullets appeared successfully | PASS |
| TC020 | Bullet reaches top | Bullet disappears off screen | Bullet disappeared successfully | PASS |
| TC021 | Player movement | Cannon still moves left and right | Cannon moved in both directions | PASS |

## Revision 6 – Add First Invader

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC022 | Launch game | First invader appears on screen | Passed |
| TC023 | Player movement | Player still moves left and right | Passed |
| TC024 | Shooting | Player can still fire bullets | Passed |

## Revision 7 - Add Multiple Invaders

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC025 | Launch game | Five invaders appear across the screen | Passed |
| TC026 | Player movement | Player can still move left and right | Passed |
| TC027 | Player shooting | Player can still fire multiple bullets | Passed |

## Revision 8 - Add Alien Sprites

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC028 | Launch game | Five alien sprites appear | Passed |
| TC029 | Display images | Alien images load correctly | Passed |
| TC030 | Player movement and shooting | Existing controls still work | Passed |

## Revision 9 - Improve Alien Graphics

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC031 | Launch game | Alien sprites display correctly | Passed |
| TC032 | Background transparency | No white backgrounds visible | Passed |
| TC033 | Alien sizing | All three alien designs display at suitable sizes | Passed |
| TC034 | Player controls | Player can move left/right and shoot bullets | Passed |

## Revision 10 - Add Invader Movement

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC035 | Launch game | Game launches successfully with invaders visible | Passed |
| TC036 | Invader movement | All five invaders move horizontally to the right | Passed |
| TC037 | Multiple invaders | All five invaders move independently in the game | Passed |

## Revision 11 - Add Right-Edge Detection

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC038 | Right-edge detection | Invaders reverse direction when reaching the right edge | Passed |
| TC039 | Movement speed | Invaders move smoothly at the adjusted speed | Passed |

## Revision 12 - Add Left-Edge Detection

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC040 | Left-edge detection | Invaders reverse direction when reaching the left edge | Passed |
| TC041 | Continuous movement | Invaders move repeatedly from left to right and back | Passed |
| TC042 | Player controls | Player movement and shooting still work | Passed |

## Revision 13 - Add Collision Rectangles

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC043 | Bullet rectangles | Collision rectangles are created for bullets | Passed |
| TC044 | Invader rectangles | Collision rectangles are created for all five invaders | Passed |
| TC045 | Gameplay check | Aliens, player movement and shooting still work | Passed |

## Revision 14 - Add Bullet and Invader Collision Detection

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC046 | Bullet collision | Bullet collision with an invader is detected | Passed |
| TC047 | Collision message | Terminal displays a message when a bullet hits an invader | Passed |
| TC048 | Gameplay check | Player movement and invader movement still work | Passed |

## Revision 15 - Remove Invaders When Hit

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC049 | Shoot invader | Invader disappears when hit by a bullet | Passed |
| TC050 | Multiple invaders | Other invaders remain after one is destroyed | Passed |
| TC051 | Gameplay check | Remaining invaders continue moving | Passed |


## Revision 16 - Remove Bullets After Collision

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC052 | Shoot an invader | Invader and bullet both disappear when hit | Passed |
| TC053 | Fire multiple bullets | Multiple bullets travel upwards normally | Passed |
| TC054 | Hit different invaders | Each hit removes the correct invader and bullet | Passed |
| TC055 | Miss an invader | Bullet continues upwards and disappears off-screen | Passed |

## Revision 17 - Invader Shooting

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC056 | Enemy shooting | Invaders fire bullets periodically | Passed |
| TC057 | Enemy bullet movement | Enemy bullets travel downwards | Passed |
| TC058 | Enemy bullet appearance | Enemy bullets appear red | Passed |
| TC059 | Player shooting check | Player bullets still destroy invaders | Passed |

## Revision 18 - Enemy Bullet Collision Detection

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC060 | Enemy bullet collision | Red bullet detects collision with player | Passed |
| TC061 | Collision message | Terminal displays Player hit! | Passed |
| TC062 | Bullet removal | Enemy bullet disappears after hitting player | Passed |
| TC063 | Multiple collisions | Each bullet registers only one hit | Passed |

## Revision 19 - Player Lives Display

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC064 | Initialise player lives | Player starts with 3 lives | Passed |
| TC065 | Display lives counter | Lives: 3 appears in the top-left corner | Passed |
| TC066 | Game launch | Game launches without errors after adding lives display | Passed |
| TC067 | Gameplay check | Player movement and shooting continue working | Passed |

## Revision 20 - Player Lives Decrease

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC068 | First enemy hit | Player lives decrease from 3 to 2 | Passed |
| TC069 | Second enemy hit | Player lives decrease from 2 to 1 | Passed |
| TC070 | Third enemy hit | Player lives decrease from 1 to 0 | Passed |
| TC071 | Multiple enemy hits | Each bullet reduces lives only once | Passed |
| TC072 | Lives display | Lives counter updates after each hit | Passed |

## Revision 21 - Player respawn 

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC073 | Player hit | Player loses one life when hit  | Passed |
| TC074 | Player position reset | Player returns to the centre after being hit | Passed |
| TC075 | Gameplay continuation | Game continues after player respawns | Passed |
| TC076 | Repeated hits | Player can be hit and respawn multiple times | Passed |

## Revision 22 - Fix Invader Edge Detection

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC077 | Game launch | Game displays correctly | Passed |
| TC078 | Invader movement | Invaders move and change direction at screen edges | Passed |
| TC079 | Destroy all invaders | Game does not crash when invader list is empty | Passed |
| TC080 | Game loop | Game continues running normally | Passed |

## Revision 23 - Game Over Screen

| Test ID | Test | Expected Result | Actual Result |
|---|---|---|---|
| TC081 | Initialise game | Player starts with 3 lives | Passed |
| TC082 | Lose lives | Each enemy bullet hit removes one life | Passed |
| TC083 | Game over condition | Game over activates when lives reach zero | Passed |
| TC084 | Game over message | GAME OVER appears on screen | Passed |
| TC085 | Movement restriction | Player cannot move after game over | Passed |
| TC086 | Shooting restriction | Player cannot shoot after game over | Passed |
| TC087 | Game stability | Game window remains open after game over | Passed |

## Revision 24 – Alien Formation and Enemy Shooting

### Testing

| Test | Expected Result | Status |
|---|---|---|
| Alien formation | 15 aliens appear in three rows of five | PASS |
| Alien designs | Three different alien designs are displayed | PASS |
| Alien movement | Aliens move horizontally across the screen | PASS |
| Random enemy shooting | Random eligible front-row aliens fire bullets | PENDING |
| Front-row shooting restriction | Aliens behind the front row cannot shoot through aliens in front | PENDING |

### Revision 25 – Enemy Shooting Logic and Firing Speed

| Test | Expected Result | Result |
|---|---|---|
| Enemy shooting | Aliens fire bullets towards the player | PASS |
| Front-row shooting | Only the lowest surviving alien in each column can shoot | PASS |
| Alien blocking | Aliens behind the front row cannot shoot through other aliens | PASS |
| Shooting frequency | Enemy bullets fire at a manageable rate | PASS |

**Changes made:**
- Corrected enemy shooting logic.
- Restricted shooting to the lowest surviving alien in each column.
- Adjusted enemy shooting delay from 10 to 45.
- Tested and improved enemy shooting behaviour.

**Outcome:** Enemy shooting behaviour improved and tested successfully.

## Revision 26 – Final Alien Sprite Size Testing

### Changes Made
- Adjusted all three alien image sizes to 35 x 35 pixels.
- Ensured all three alien types appear consistent in size.
- Improved the overall appearance and alignment of the alien formation.

### Testing Results

| Test | Expected Result | Result |
|---|---|---|
| Alien size consistency | All three alien types appear the same size | PASS |
| Alien formation | All 15 aliens display in three rows of five | PASS |
| Alien appearance | All three alien types remain recognisable | PASS |
| Game window | Game launches successfully after the changes | PASS |

### Outcome
The updated alien sprites display consistently across all three rows. The game was launched successfully and the updated formation was visually checked.

## Final Requirement 2 Testing

| Test | Expected Result | Result |
|---|---|---|
| Continuous player shooting | Player can fire multiple bullets continuously | PASS |
| Player bullet movement | Bullets travel upwards | PASS |
| Collision detection | Invaders disappear when hit | PASS |
| Enemy shooting | Invaders fire bullets towards the player | PASS |
| Enemy shooting logic | Only the lowest surviving invader in each column can shoot | PASS |
| Player loses lives | Lives decrease when hit by an enemy bullet | PASS |
| Player respawns | Player returns to the centre after being hit | PASS |
| Game Over | Game Over message appears when lives reach zero | PASS |

### Final Outcome

All functionality associated with Requirement 2 was implemented and tested successfully.

The player can shoot multiple bullets, destroy invaders through collision detection, lose lives when hit by enemy bullets, and respawn at the centre of the screen. When all lives are lost, the Game Over message is displayed.