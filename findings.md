# Findings & Decisions

## Requirements
### Game Concept
- **Title**: 百世行 (Century Journey)
- **Setting**: 1990s China - a period of rapid economic and social change
- **Genre**: Text-based adventure game with branching narrative
- **Platform**: Command-line interface (Python)

### Core Features
- Multiple choice-driven narrative paths
- Different life outcomes based on player decisions
- 90s China atmosphere and cultural context
- Simple command-line interface
- Save/load game functionality

### Game Mechanics
- Text-based story presentation
- Branching narrative with multiple endings
- Character stats/attributes that influence outcomes
- Decision points that affect future options

## Research Findings
### 1990s China Context
- Economic reforms and opening-up policies
- Rise of entrepreneurship and private business
- Migration from rural to urban areas
- Education system expansion
- Changing social values and aspirations

### Game Themes
- Education vs early employment
- Rural vs urban life choices
- Traditional values vs modern opportunities
- Family expectations vs personal dreams
- Economic opportunities and risks

## Technical Decisions
| Decision | Rationale |
|----------|-----------|
| Python as primary language | Cross-platform, rich text processing, easy file I/O for saves |
| JSON for save format | Human-readable, lightweight, easy to implement |
| Modular chapter structure | Easier to add new story branches |
| Simple text interface | Focus on story over graphics, authentic 90s feel |

## Issues Encountered
| Issue | Resolution |
|-------|------------|

## Resources
- Python 3.x standard library
- JSON module for save/load functionality
