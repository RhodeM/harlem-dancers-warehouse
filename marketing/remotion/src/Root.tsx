import React from 'react';
import {Composition} from 'remotion';
import {Promo} from './Promo';
import {Poster} from './Poster';
import {CleanPoster} from './Clean';
import {Founder} from './Founder';
import {Carousel, Giving} from './Social';

export const Root: React.FC = () => (
  <>
    <Composition id="Vertical" component={Promo} durationInFrames={900} fps={30} width={1080} height={1920} defaultProps={{v: true}} />
    <Composition id="Wide" component={Promo} durationInFrames={900} fps={30} width={1920} height={1080} defaultProps={{v: false}} />
    <Composition id="VerticalAI" component={Promo} durationInFrames={900} fps={30} width={1080} height={1920} defaultProps={{v: true, ai: true}} />
    <Composition id="WideAI" component={Promo} durationInFrames={900} fps={30} width={1920} height={1080} defaultProps={{v: false, ai: true}} />
    <Composition id="PosterPortrait" component={Poster} durationInFrames={1} fps={30} width={1080} height={1350} defaultProps={{kind: 'portrait' as const}} />
    <Composition id="PosterStory" component={Poster} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{kind: 'story' as const}} />
    <Composition id="FounderV" component={Founder} durationInFrames={1350} fps={30} width={1080} height={1920} defaultProps={{v: true, kids: true}} />
    <Composition id="FounderW" component={Founder} durationInFrames={1350} fps={30} width={1920} height={1080} defaultProps={{v: false, kids: true}} />
    <Composition id="FounderVSolo" component={Founder} durationInFrames={1350} fps={30} width={1080} height={1920} defaultProps={{v: true, kids: false}} />
    <Composition id="FounderWSolo" component={Founder} durationInFrames={1350} fps={30} width={1920} height={1080} defaultProps={{v: false, kids: false}} />
    <Composition id="Carousel1" component={Carousel} durationInFrames={1} fps={30} width={1080} height={1350} defaultProps={{slide: 1}} />
    <Composition id="Carousel2" component={Carousel} durationInFrames={1} fps={30} width={1080} height={1350} defaultProps={{slide: 2}} />
    <Composition id="Carousel3" component={Carousel} durationInFrames={1} fps={30} width={1080} height={1350} defaultProps={{slide: 3}} />
    <Composition id="Carousel4" component={Carousel} durationInFrames={1} fps={30} width={1080} height={1350} defaultProps={{slide: 4}} />
    <Composition id="GivingPost" component={Giving} durationInFrames={1} fps={30} width={1080} height={1350} />
    <Composition id="CleanPortrait" component={CleanPoster} durationInFrames={1} fps={30} width={1080} height={1350} defaultProps={{kind: 'portrait' as const}} />
    <Composition id="CleanStory" component={CleanPoster} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{kind: 'story' as const}} />
    <Composition id="CleanLand" component={CleanPoster} durationInFrames={1} fps={30} width={1920} height={1080} defaultProps={{kind: 'land' as const}} />
    <Composition id="PosterLand" component={Poster} durationInFrames={1} fps={30} width={1920} height={1080} defaultProps={{kind: 'land' as const}} />
  </>
);
