import { Component, signal } from '@angular/core';
import { RouterOutlet } from '@angular/router';

import { ApiDemo } from './api-demo/api-demo';
import { SignalDemo } from './signal-demo/signal-demo';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, SignalDemo, ApiDemo],
  templateUrl: './app.html',
  styleUrl: './app.scss',
})
export class App {
  protected readonly title = signal('Base template');
}
